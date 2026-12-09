"""Repair only saved face UVs; preserve every geometry/material/source field.

R2 joins same-texture faces at <=5 degree dihedral by shared UV vertices. A
bounded, reweighted as-rigid-as-possible solve retains a nominal 16 px/m target,
then reports its actual principal stretch. It does not claim exact isometry or
Style Guide acceptance. r1, adopted geometry, C/J and cycle specimens are never
rewritten. This is an offline design-document tool, not Minecraft code.
"""
from __future__ import annotations
import argparse
import base64
import copy
import hashlib
import itertools
import json
import math
from collections import defaultdict
from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import factorized

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
REPO = OUT.parents[2]
SITES = ("futaiwa", "estuary", "coast", "volcano")
JOIN_ANGLE_DEGREES = 5.0
PHASE_TOLERANCE_PX = 0.05
PERIOD_PX = 16.0
ITERATIONS = 200
SOURCE_COMMIT = "0dd5b28df4de311a0827138527cef2e1ef78d4bd"
KNOWN_SHA = {
    "futaiwa": "96c515f2bd6edcb85c00002f6895a6dc0946ee2466df2c34f42112fa6075bbb3",
    "estuary": "2b2567f93209df8f5ea63b53d12c0c9ef64401b1d11b99208c308f2f8a1924cb",
    "coast": "8b4278e2b48a7ad055b45d9b43e12998e81fdd93add176fbde381fbfc2a535de",
    "volcano": "a08e008b8e2f29d0595f5412f3308d120fab55364737a63dcd44a6b90223472a",
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def structural_hash(doc):
    clone = copy.deepcopy(doc)
    for element in clone["elements"]:
        for face in element.get("faces", {}).values():
            face.pop("uv", None)
    return hashlib.sha256(json.dumps(clone, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def validate_textures(doc):
    for texture in doc["textures"]:
        source = texture.get("source", "")
        if not source.startswith("data:image/png;base64,"):
            raise ValueError("Saved embedded PNG is required")
        pixels = np.asarray(Image.open(BytesIO(base64.b64decode(source.split(",", 1)[1]))).convert("RGBA"))
        if pixels.shape[:2] != (256, 256) or not np.array_equal(pixels, np.tile(pixels[:16, :16], (16, 16, 1))):
            raise ValueError("Per-face integer-period offsets require an exactly repeated native 16px tile")
        if texture.get("uv_width") != 256 or texture.get("uv_height") != 256:
            raise ValueError("UV units must equal texture pixels")


def mesh_records(doc):
    faces, incidence = [], defaultdict(list)
    origin = np.array(doc["unhandled_root_fields"]["world_origin_m"], float)
    for ei, element in enumerate(doc["elements"]):
        if element.get("type") != "mesh" or np.any(np.asarray(element.get("rotation", [0, 0, 0]), float)):
            raise ValueError("Only saved baked meshes are supported")
        for name, face in element["faces"].items():
            ids = face["vertices"]
            p = np.array([element["vertices"][v] for v in ids], float)/16 + origin
            uv = np.array([face["uv"][v] for v in ids], float)
            normal = np.cross(p[1]-p[0], p[-1]-p[0])
            normal /= np.linalg.norm(normal)
            idx = len(faces)
            faces.append({"element": ei, "element_name": element["name"], "face_name": name,
                          "ids": ids, "p": p, "uv": uv, "normal": normal,
                          "contact": "retained-contact" in element["name"], "texture": face["texture"]})
            for a in range(len(ids)):
                b = (a+1) % len(ids)
                ka, kb = tuple(np.round(p[a], 7)), tuple(np.round(p[b], 7))
                key = tuple(sorted((ka, kb)))
                incidence[key].append((idx, a, b) if ka == key[0] else (idx, b, a))
    edges, nonmanifold = [], []
    for key, adjacent in incidence.items():
        if len(adjacent) > 2:
            nonmanifold.append({"edge_m": key, "incident_faces": len(adjacent)})
        # All pairs are inspected, including the original few nonmanifold edges.
        for (i, ia, ib), (j, ja, jb) in itertools.combinations(adjacent, 2):
            if faces[i]["texture"] != faces[j]["texture"]:
                continue
            angle = math.degrees(math.acos(np.clip(np.dot(faces[i]["normal"], faces[j]["normal"]), -1, 1)))
            edges.append({"a": i, "b": j, "ai": (ia, ib), "bi": (ja, jb),
                          "angle": angle, "length": float(np.linalg.norm(np.array(key[1])-key[0])),
                          "world_edge_m": key, "nonmanifold": len(adjacent) > 2})
    return faces, edges, nonmanifold


def groups_from_edges(faces, edges, cutoff):
    parent = np.arange(len(faces))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for e in edges:
        if e["angle"] <= cutoff:
            parent[find(e["a"])] = find(e["b"])
    groups = defaultdict(list)
    for i in range(len(faces)):
        groups[find(i)].append(i)
    return sorted(groups.values(), key=lambda g: (-len(g), g[0]))


def solve_chart(faces, group, iterations):
    lookup, positions, face_ids, triangles = {}, [], [], []
    for fi in group:
        ids = []
        for v in faces[fi]["p"]:
            key = tuple(np.round(v, 7))
            if key not in lookup:
                lookup[key] = len(positions)
                positions.append(v)
            ids.append(lookup[key])
        face_ids.append(ids)
        for j in range(1, len(ids)-1):
            triangles.append([ids[0], ids[j], ids[j+1]])
    p, tri = np.array(positions), np.array(triangles)
    a, b = p[tri[:, 1]]-p[tri[:, 0]], p[tri[:, 2]]-p[tri[:, 0]]
    la = np.linalg.norm(a, axis=1)
    qx = (a*b).sum(1)/la
    qy = np.linalg.norm(np.cross(a, b), axis=1)/la
    q = np.stack([np.zeros((len(tri), 2)), np.stack([la, np.zeros(len(tri))], -1), np.stack([qx, qy], -1)], 1)*16
    normal = np.cross(a, b).sum(0)
    normal /= np.linalg.norm(normal)
    # Same preferred orientation as the saved source, but once per chart.
    axis = np.array([1., 0, 0])-normal*normal[0] if abs(normal[1]) > .55 else np.cross([0, 1, 0], normal)
    axis /= np.linalg.norm(axis)
    axis2 = np.cross(normal, axis)
    uv = (p-p[0]) @ np.stack([axis, axis2], 1)*16
    edge_a, edge_b = uv[tri[:, 1]]-uv[tri[:, 0]], uv[tri[:, 2]]-uv[tri[:, 0]]
    initial_area_sign = edge_a[:, 0]*edge_b[:, 1]-edge_a[:, 1]*edge_b[:, 0]
    if np.any(initial_area_sign <= 0):
        raise ValueError("Chart does not admit the tested positive tangent-plane initialisation")
    ii, jj = tri[:, [0, 1, 2]], tri[:, [1, 2, 0]]
    qe = q[:, [1, 2, 0]]-q[:, [0, 1, 2]]
    basew = 1/np.maximum((qe*qe).sum(-1), 1e-12)
    weights, stiffness = basew.copy(), np.ones(len(tri))
    rows = np.r_[ii.ravel(), jj.ravel(), ii.ravel(), jj.ravel()]
    cols = np.r_[ii.ravel(), jj.ravel(), jj.ravel(), ii.ravel()]
    qinv = np.linalg.inv(np.stack([q[:, 1]-q[:, 0], q[:, 2]-q[:, 0]], 1))
    def factor(weights):
        vals = np.r_[weights.ravel(), weights.ravel(), -weights.ravel(), -weights.ravel()]
        laplacian = coo_matrix((vals, (rows, cols)), shape=(len(p), len(p))).tocsc()
        return factorized(laplacian[1:, 1:])
    solve = factor(weights)
    delta = 0.
    for it in range(iterations):
        if it and it % 20 == 0:
            differential = np.stack([uv[tri[:, 1]]-uv[tri[:, 0]], uv[tri[:, 2]]-uv[tri[:, 0]]], 1)
            sv = np.linalg.svd(qinv @ differential, compute_uv=False)
            deviation = np.max(abs(sv-1), axis=1)
            # Numerical weighting scale only. 0.3% is NOT an adoption tolerance.
            stiffness = .5*stiffness + .5*np.maximum(1, (deviation/.003)**2)
            weights = basew*stiffness[:, None]
            solve = factor(weights)
        ue = uv[jj]-uv[ii]
        h = np.einsum("tei,tej,te->tij", qe, ue, weights)
        left, _, right = np.linalg.svd(h)
        determinant = np.linalg.det(left @ right)
        left[:, :, -1] *= np.where(determinant < 0, -1, 1)[:, None]
        rotation = left @ right
        target = np.einsum("tei,tij->tej", qe, rotation)
        rhs = np.zeros((len(p), 2))
        np.add.at(rhs, ii.ravel(), (-weights[:, :, None]*target).reshape(-1, 2))
        np.add.at(rhs, jj.ravel(), (weights[:, :, None]*target).reshape(-1, 2))
        new = np.zeros_like(uv)
        new[1:, 0] = solve(rhs[1:, 0])
        new[1:, 1] = solve(rhs[1:, 1])
        delta = float(np.max(abs(new-uv)))
        uv = new
        if delta < 1e-8:
            break
    # Restore the root face's saved orientation and phase by ONE rigid chart
    # transform. This does not alter density or any inter-face continuity.
    root_uv, old_root = uv[face_ids[0]], faces[group[0]]["uv"]
    left, _, right = np.linalg.svd((root_uv-root_uv.mean(0)).T @ (old_root-old_root.mean(0)))
    if np.linalg.det(left @ right) < 0:
        left[:, -1] *= -1
    uv = (uv-root_uv.mean(0)) @ (left @ right)+old_root.mean(0)
    differential = np.stack([uv[tri[:, 1]]-uv[tri[:, 0]], uv[tri[:, 2]]-uv[tri[:, 0]]], 1)
    flips = int((np.linalg.det(qinv @ differential) <= 0).sum())
    if flips:
        raise ValueError("UV foldover in repaired chart")
    # Intrinsic angle defect at interior chart vertices demonstrates why an
    # exact isometric planar map is not available for these curved patches.
    angle_sum = np.zeros(len(p))
    edge_counts = defaultdict(int)
    for i in range(3):
        v0 = p[tri[:, (i+1) % 3]]-p[tri[:, i]]
        v1 = p[tri[:, (i+2) % 3]]-p[tri[:, i]]
        c = (v0*v1).sum(1)/(np.linalg.norm(v0, axis=1)*np.linalg.norm(v1, axis=1))
        np.add.at(angle_sum, tri[:, i], np.arccos(np.clip(c, -1, 1)))
    for u, v in zip(ii.ravel(), jj.ravel()):
        edge_counts[tuple(sorted((int(u), int(v))))] += 1
    boundary = {v for edge, count in edge_counts.items() if count != 2 for v in edge}
    interior = [i for i in range(len(p)) if i not in boundary]
    defects = np.degrees(2*np.pi-angle_sum[interior])
    return [uv[ids] for ids in face_ids], {
        "faces": len(group), "vertices": len(p), "iterations": it+1,
        "last_uv_step_px": delta, "uv_foldovers": flips,
        "interior_vertices": len(interior),
        "interior_vertices_with_angle_defect_over_1e_5_degrees": int((abs(defects) > 1e-5).sum()),
        "maximum_intrinsic_angle_defect_degrees": float(np.max(abs(defects), initial=0)),
    }


def seam_metrics(faces, edges, uv):
    bins = {"all_same_material": [], "retained_contact_internal": [], "retained_contact_interface": [],
            "nonmanifold_same_material": [], **{f"angle_le_{n}": [] for n in (5, 10, 15, 30)}}
    examples = []
    for e in edges:
        delta = uv[e["a"]][list(e["ai"])]-uv[e["b"]][list(e["bi"])]
        # The difference is linear along a shared edge. The maximum wrapped
        # phase occurs at an endpoint or at 8+16*k. Check that analytically,
        # so even multiple integer windings cannot hide between samples.
        lo, hi = np.minimum(delta[0], delta[1]), np.maximum(delta[0], delta[1])
        crosses_half_period = np.ceil((lo-8)/16) <= np.floor((hi-8)/16)
        endpoint_max = np.max(abs((delta+8) % 16-8), axis=0)
        jump = float(np.max(np.where(crosses_half_period, 8., endpoint_max)))
        row = (jump, e["length"])
        bins["all_same_material"].append(row)
        for n in (5, 10, 15, 30):
            if e["angle"] <= n:
                bins[f"angle_le_{n}"].append(row)
        contact = int(faces[e["a"]]["contact"])+int(faces[e["b"]]["contact"])
        if contact:
            bins["retained_contact_internal" if contact == 2 else "retained_contact_interface"].append(row)
        if e["nonmanifold"]:
            bins["nonmanifold_same_material"].append(row)
        if e["angle"] <= 5 and jump > PHASE_TOLERANCE_PX:
            examples.append({"phase_jump_px": jump, "angle_degrees": e["angle"],
                             "world_edge_m": e["world_edge_m"],
                             "faces": [{"element": faces[i]["element_name"], "face": faces[i]["face_name"]} for i in (e["a"], e["b"])]})
    result = {}
    for name, rows in bins.items():
        x = np.array(rows).reshape(-1, 2)
        seam = x[:, 0] > PHASE_TOLERANCE_PX
        result[name] = {"shared_edges": len(x), "seams_over_0_05px": int(seam.sum()),
                        "max_phase_jump_px": float(x[:, 0].max(initial=0)),
                        "shared_length_m": float(x[:, 1].sum()), "seam_length_m": float(x[seam, 1].sum())}
    result["largest_low_angle_seam_examples"] = sorted(examples, key=lambda x: -x["phase_jump_px"])[:8]
    return result


def density_metrics(faces, uv):
    ratios, areas, records = [], [], []
    for face, quv in zip(faces, uv):
        for j in range(1, len(quv)-1):
            p = face["p"][[0, j, j+1]]
            u = quv[[0, j, j+1]]
            a, b = p[1]-p[0], p[2]-p[0]
            length = np.linalg.norm(a)
            q = np.array([[length, 0], [a.dot(b)/length, np.linalg.norm(np.cross(a, b))/length]])*16
            differential = np.array([u[1]-u[0], u[2]-u[0]])
            sv = np.linalg.svd(np.linalg.inv(q) @ differential, compute_uv=False)
            area = float(np.linalg.norm(np.cross(a, b))/2)
            ratios.extend(sv)
            areas.extend([area, area])
            records.append({"element": face["element_name"], "face": face["face_name"],
                            "center_m": p.mean(0).tolist(), "principal_density_px_per_m": (sv*16).tolist(),
                            "max_abs_deviation_percent": float(np.max(abs(sv-1))*100)})
    ratio, area = np.asarray(ratios), np.asarray(areas)
    dev = abs(ratio-1)*100
    return {"target_px_per_m": 16, "min_px_per_m": float(ratio.min()*16), "max_px_per_m": float(ratio.max()*16),
            "median_abs_deviation_percent": float(np.median(dev)),
            "p95_abs_deviation_percent": float(np.quantile(dev, .95)),
            "p99_abs_deviation_percent": float(np.quantile(dev, .99)),
            "max_abs_deviation_percent": float(dev.max()),
            "area_weighted_mean_abs_deviation_percent": float(np.average(dev, weights=area)),
            "exact_16px_per_m": bool(dev.max() < 1e-4),
            "worst_density_faces": sorted(records, key=lambda x: -x["max_abs_deviation_percent"])[:12]}


def preserve_input_hashes():
    paths = sorted((OUT/"models").glob("*-r1.bbmodel"))+sorted((OUT/"models").glob("cycle-*.bbmodel"))
    paths += sorted((OUT/"figures").glob("cycle-*.png"))
    paths += [REPO/"docs/progress/09.1-01/futaiwa/terrain/route.csv", REPO/"docs/progress/09.1-01/futaiwa/terrain/basin.npz",
              REPO/"docs/experience-design/review-sources/tree-revision/T076-121.bbmodel",
              REPO/"docs/progress/09.1-02/futaiwa/foot/inputs/T076-121.json",
              REPO/"docs/progress/09.1-02/futaiwa/foot/wood/model/foot.npy",
              REPO/"docs/progress/09.1-02/futaiwa/meadow/Futaiwa-Meadow-Design.md",
              REPO/"docs/progress/09.1-02/futaiwa/meadow/plants/source-inputs-delta.npz"]
    return {str(p.relative_to(REPO)): sha(p) for p in paths}


def repair_site(site, iterations):
    source, target = OUT/"models"/f"{site}-r1.bbmodel", OUT/"models"/f"{site}-r2.bbmodel"
    if sha(source) != KNOWN_SHA[site]:
        raise ValueError("Source differs from the verified recovery commit: "+site)
    doc = json.loads(source.read_text())
    validate_textures(doc)
    faces, edges, nonmanifold = mesh_records(doc)
    groups = groups_from_edges(faces, edges, JOIN_ANGLE_DEGREES)
    before_uv = [f["uv"].copy() for f in faces]
    uv = [q.copy() for q in before_uv]
    charts = []
    for group in groups:
        if len(group) == 1:
            continue
        mapped, chart = solve_chart(faces, group, iterations)
        for fi, q in zip(group, mapped):
            # The 256px image is an exact repeated tile. One common shift per
            # entire face preserves its mapping and every shared-edge phase.
            q = q-np.floor(q.min(0)/PERIOD_PX)*PERIOD_PX
            uv[fi] = np.round(q, 7)
        charts.append(chart)
    if any(np.any(q < -1e-6) or np.any(q > 256+1e-6) for q in uv):
        raise ValueError("A repaired face exceeds the saved repeated texture sheet")
    after = seam_metrics(faces, edges, uv)
    if after["angle_le_5"]["seams_over_0_05px"]:
        raise ValueError("Low-angle shared-edge continuity failed")
    result = copy.deepcopy(doc)
    for face, q in zip(faces, uv):
        result["elements"][face["element"]]["faces"][face["face_name"]]["uv"] = {v: q[k].tolist() for k, v in enumerate(face["ids"])}
    if structural_hash(doc) != structural_hash(result):
        raise ValueError("Non-UV model field was changed")
    target.write_text(json.dumps(result, ensure_ascii=False, separators=(",", ":"))+"\n")
    reopened = json.loads(target.read_text())
    if reopened != result or structural_hash(reopened) != structural_hash(doc):
        raise ValueError("Saved model roundtrip failed")
    density = density_metrics(faces, uv)
    report = {"source_path": str(source.relative_to(OUT)), "path": str(target.relative_to(OUT)),
              "source_sha256": sha(source), "output_sha256": sha(target),
              "structural_sha256": structural_hash(doc), "all_fields_except_face_uv_unchanged": True,
              "geometry_materials_and_root_metadata_unchanged": True,
              "retained_contact_uv_changed_faces": sum(f["contact"] and not np.array_equal(a, b) for f, a, b in zip(faces, before_uv, uv)),
              "changed_uv_faces": sum(not np.array_equal(a, b) for a, b in zip(before_uv, uv)),
              "before": seam_metrics(faces, edges, before_uv), "after": after,
              "density": density, "before_density": density_metrics(faces, before_uv),
              "chart_count": len(groups), "largest_chart_faces": max(map(len, groups)),
              "bounded_iterations_per_chart": iterations, "uv_foldovers": sum(c["uv_foldovers"] for c in charts),
              "curved_interior_vertices": sum(c["interior_vertices_with_angle_defect_over_1e_5_degrees"] for c in charts),
              "maximum_intrinsic_angle_defect_degrees": max((c["maximum_intrinsic_angle_defect_degrees"] for c in charts), default=0),
              "nonmanifold_source_edges": nonmanifold, "nonmanifold_pairs_included_in_metrics": True,
              "low_angle_continuity_pass": True, "strict_style_ratio_pass": density["exact_16px_per_m"],
              "adoption": "未判定。連続UV候補。原寸比率の残差は採用許容値ではない。"}
    print(json.dumps({"site": site, "r2": str(target), "low_angle_seams_after": 0,
                      "max_density_deviation_percent": density["max_abs_deviation_percent"],
                      "output_sha256": report["output_sha256"]}), flush=True)
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--site", choices=SITES)
    parser.add_argument("--iterations", type=int, default=ITERATIONS)
    args = parser.parse_args()
    protected = preserve_input_hashes()
    sites = [args.site] if args.site else SITES
    reports = {site: repair_site(site, args.iterations) for site in sites}
    if preserve_input_hashes() != protected:
        raise ValueError("A preserved original/adopted input changed")
    path = OUT/("uv-continuity-check-"+args.site+".json" if args.site else "uv-continuity-check.json")
    summary = {"version": "P01-UV2-20261210", "source_commit": SOURCE_COMMIT,
               "method": "Shared-vertex continuous charts, bounded reweighted ARAP, one rigid root-face phase alignment, then whole-face integer-tile offsets.",
               "scope": "Only face UV dictionaries in four new r2 copies. All r1 and material-cycle sources preserved.",
               "thresholds": {"join_dihedral_degrees": JOIN_ANGLE_DEGREES, "phase_tolerance_px": PHASE_TOLERANCE_PX,
                              "target_px_per_m": 16, "phase_measurement": "analytic maximum over each entire linear edge", "iterations_per_chart_limit": args.iterations,
                              "reweight_scale_relative": .003, "reweight_scale_is_adoption_tolerance": False},
               "strict_style_ratio_pass": all(r["strict_style_ratio_pass"] for r in reports.values()),
               "limitations": ["Zero seam count applies to same-texture adjacent faces at <=5 degrees; 10/15/30 degree strata are separately reported.",
                               "The target remains 16px/m. Nonzero principal stretch is measured, not adopted as a new tolerance.",
                               "Intrinsic angle defects exist on fixed curved patches; exact per-face isometry and loop closure cannot both hold there.",
                               "Original nonmanifold edges are retained and every same-material incident pair is inspected.",
                               "Offline saved-JSON inspection only; no Minecraft run, adoption, or new terrain geometry."],
               "preserved_inputs": {"byte_identical_before_after": True, "sha256": protected},
               "models": reports, "tool_sha256": sha(__file__)}
    path.write_text(json.dumps(summary, ensure_ascii=False, indent=2)+"\n")


if __name__ == "__main__":
    main()
