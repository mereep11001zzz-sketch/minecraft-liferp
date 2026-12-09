"""Verify saved design data, not Minecraft implementation or runtime behaviour.

Clips triangles against each 0.60 m support square; independently checks the
historical 32 x 256 collision approximation; reads saved BBMODEL and PNG bytes.
"""
from __future__ import annotations

import base64
import hashlib
import json
import math
import subprocess
from collections import Counter
from datetime import datetime, timezone, timedelta
from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
REPO = OUT.parents[2]
BASELINE = "e7d6e2ca154af10762dc82b4fcd7cf627dbe97a9"
SOURCE = REPO / "docs/progress/09.1-01/futaiwa/terrain"
MODEL_NAMES = ["futaiwa-r1", "estuary-r1", "coast-r1", "volcano-r1", "boundary-r1"]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def clip_polygon(poly, axis, bound, keep_greater):
    """Sutherland-Hodgman clipping with Y interpolated on the original plane."""
    if not len(poly):
        return []
    clipped = []
    a = np.asarray(poly[-1], dtype=float)
    inside_a = a[axis] >= bound if keep_greater else a[axis] <= bound
    for b in poly:
        b = np.asarray(b, dtype=float)
        inside_b = b[axis] >= bound if keep_greater else b[axis] <= bound
        if inside_a != inside_b:
            t = (bound - a[axis]) / (b[axis] - a[axis])
            cross = a + t * (b - a)
            cross[axis] = bound
            clipped.append(cross)
        if inside_b:
            clipped.append(b)
        a, inside_a = b, inside_b
    return clipped


def clipped_highest(tri, x, z, half=.30):
    poly = list(np.asarray(tri, dtype=float))
    for axis, bound, greater in [(0, x-half, True), (0, x+half, False),
                                  (2, z-half, True), (2, z+half, False)]:
        poly = clip_polygon(poly, axis, bound, greater)
        if not poly:
            return -math.inf
    return max(p[1] for p in poly)


def surface_support(corners, x, z):
    highest = -math.inf
    nz, nx, _ = corners.shape
    for iz in range(max(0, math.floor(z-.30)), min(nz, math.floor(z+.30)+1)):
        for ix in range(max(0, math.floor(x-.30)), min(nx, math.floor(x+.30)+1)):
            nw, ne, sw, se = corners[iz, ix]
            p = np.array([[ix, nw, iz], [ix+1, ne, iz],
                          [ix, sw, iz+1], [ix+1, se, iz+1]], float)
            for inds in [(0, 2, 3), (0, 3, 1)]:
                highest = max(highest, clipped_highest(p[list(inds)], x, z))
    return highest


def quantized_support(corners, x, z):
    """Historical check_collision.py formula, not a runtime execution.

    Positive-overlap subcolumns are selected horizontally. Each uses its centre
    height, rounded by floor(y * 256 + .5) / 256. Preserve this error separately.
    """
    xs = np.arange(math.floor((x-.30)*32), math.ceil((x+.30)*32))
    zs = np.arange(math.floor((z-.30)*32), math.ceil((z+.30)*32))
    xx, zz = np.meshgrid((xs+.5)/32, (zs+.5)/32)
    ix, iz = np.floor(xx).astype(int), np.floor(zz).astype(int)
    u, v = xx-ix, zz-iz
    c = corners[iz, ix]
    height = np.where(u >= v,
                      c[..., 0] + (c[..., 1]-c[..., 0])*u + (c[..., 3]-c[..., 1])*v,
                      c[..., 0] + (c[..., 3]-c[..., 2])*u + (c[..., 2]-c[..., 0])*v)
    return float(np.floor(height*256+.5).max()/256)


def model_check(path):
    d = json.loads(path.read_text())
    origin = np.asarray(d.get("unhandled_root_fields", {}).get("world_origin_m", [0, 0, 0]), float)
    errors, warnings, texture_records = [], [], []
    texture_sizes = {}
    for i, t in enumerate(d.get("textures", [])):
        source = t.get("source", "")
        if not source.startswith("data:image/png;base64,"):
            errors.append({"kind": "texture_not_embedded", "texture": i})
            continue
        try:
            raw = base64.b64decode(source.split(",", 1)[1], validate=True)
            im = Image.open(BytesIO(raw)).convert("RGBA")
            im.load()
        except Exception as exc:
            errors.append({"kind": "texture_decode", "texture": i, "error": str(exc)})
            continue
        declared = (int(t.get("width", im.width)), int(t.get("height", im.height)))
        if im.size != declared:
            errors.append({"kind": "texture_dimension", "texture": i, "actual": im.size, "declared": declared})
        uvsize = np.array([t.get("uv_width", im.width), t.get("uv_height", im.height)], float)
        scale = np.array(im.size, float)/uvsize
        texture_sizes[i] = scale
        texture_sizes[t.get("uuid", str(i))] = scale
        array = np.asarray(im)
        external = OUT/"materials/repeat256"/t["name"]
        native = OUT/"materials/native16"/t["name"]
        external_status = "embedded_only"
        if external.exists():
            eq = np.array_equal(array, np.asarray(Image.open(external).convert("RGBA")))
            external_status = "repeat_sheet_equal" if eq else "repeat_sheet_differs"
            if not eq:
                errors.append({"kind": "external_repeat_differs", "texture": i, "path": str(external.relative_to(OUT))})
        elif native.exists():
            small = np.asarray(Image.open(native).convert("RGBA"))
            tiled = np.tile(small, (im.height//small.shape[0], im.width//small.shape[1], 1))
            eq = np.array_equal(array, tiled)
            external_status = "native16_tiling_equal" if eq else "native16_tiling_differs"
            if not eq:
                errors.append({"kind": "native_tile_differs", "texture": i})
        texture_records.append({"index": i, "name": t["name"], "size_px": list(im.size),
                                "embedded_png_sha256": hashlib.sha256(raw).hexdigest(),
                                "external_pixel_check": external_status})
    face_count = vertex_count = edge_count = triangle_count = 0
    degenerate_count = nonfinite_count = winding_failures = nonplanar_count = 0
    nonfinite_vertices = 0
    duplicate_faces = duplicate_triangles = 0
    face_keys, triangle_keys = {}, {}
    group_records = []
    max_edge_error_px = max_planarity_error_m = 0.0
    worst_uv = None
    world_vertices, upper_triangles = [], []
    for element in d.get("elements", []):
        name = element.get("name", "")
        if element.get("type") != "mesh":
            errors.append({"kind": "non_mesh_element", "name": name})
            continue
        if np.any(np.asarray(element.get("rotation", [0, 0, 0]), float) != 0):
            errors.append({"kind": "unbaked_rotation", "name": name})
        verts = {k: np.asarray(v, float)/16+origin for k, v in element["vertices"].items()}
        vertex_count += len(verts)
        world_vertices.extend(verts.values())
        ev = np.asarray(list(verts.values()))
        bad_vertices = int((~np.isfinite(ev).all(axis=1)).sum())
        nonfinite_vertices += bad_vertices
        if bad_vertices:
            errors.append({"kind": "nonfinite_vertices", "element": name, "count": bad_vertices})
        group_records.append({"name": name, "role": element.get("liferp_design", {}).get("role"),
                              "vertices": len(verts), "faces": len(element["faces"]),
                              "bounds_world_m": [ev.min(0).tolist(), ev.max(0).tolist()]})
        for face_id, face in element["faces"].items():
            face_count += 1
            ids = face["vertices"]
            if len(ids) < 3 or len(set(ids)) != len(ids):
                errors.append({"kind": "invalid_face_vertex_list", "element": name, "face": face_id})
                continue
            try:
                xyz = np.array([verts[k] for k in ids])
                uv = np.array([face["uv"][k] for k in ids], float)
                scale = texture_sizes[face["texture"]]
            except KeyError as exc:
                errors.append({"kind": "missing_vertex_uv_or_texture", "element": name, "face": face_id, "key": str(exc)})
                continue
            if not np.isfinite(xyz).all() or not np.isfinite(uv).all():
                nonfinite_count += 1
                continue
            key = tuple(sorted(tuple(np.round(p, 7)) for p in xyz))
            if key in face_keys:
                duplicate_faces += 1
                errors.append({"kind": "same_position_duplicate_face", "element": name, "face": face_id,
                               "first": face_keys[key]})
            else:
                face_keys[key] = [name, face_id]
            uv = uv*scale
            # Edge lengths on the physical face, independent of the builder's UV formula.
            edge_error = np.abs(np.linalg.norm(np.roll(xyz, -1, axis=0)-xyz, axis=1)*16
                                - np.linalg.norm(np.roll(uv, -1, axis=0)-uv, axis=1))
            edge_count += len(ids)
            local_error = float(edge_error.max())
            if local_error > max_edge_error_px:
                max_edge_error_px = local_error
                worst_uv = {"element": name, "face": face_id, "error_px": local_error}
            if local_error > 1e-5:
                errors.append({"kind": "uv_edge_density", "element": name, "face": face_id, "error_px": local_error})
            normals = []
            for k in range(1, len(ids)-1):
                tri = xyz[[0, k, k+1]]
                normal = np.cross(tri[1]-tri[0], tri[2]-tri[0])
                area2 = np.linalg.norm(normal)
                triangle_count += 1
                tkey = tuple(sorted(tuple(np.round(p, 7)) for p in tri))
                if tkey in triangle_keys:
                    duplicate_triangles += 1
                else:
                    triangle_keys[tkey] = [name, face_id, k-1]
                if area2 <= 1e-12:
                    degenerate_count += 1
                else:
                    normals.append(normal/area2)
                    if normal[1] > 1e-10:
                        upper_triangles.append(tri)
            if normals:
                dots = np.array(normals)@normals[0]
                if (dots < -1e-8).any():
                    winding_failures += 1
                    errors.append({"kind": "fan_winding_inconsistent", "element": name, "face": face_id})
                planarity = float(np.abs((xyz-xyz[0])@normals[0]).max())
                max_planarity_error_m = max(max_planarity_error_m, planarity)
                if len(ids) > 3 and planarity > 1e-6:
                    nonplanar_count += 1
                    errors.append({"kind": "nonplanar_polygon", "element": name, "face": face_id, "error_m": planarity})
    if degenerate_count:
        errors.append({"kind": "degenerate_fan_triangles", "count": degenerate_count})
    if nonfinite_count:
        errors.append({"kind": "nonfinite_faces", "count": nonfinite_count})
    if duplicate_triangles:
        errors.append({"kind": "same_position_duplicate_fan_triangles", "count": duplicate_triangles})
    v = np.asarray(world_vertices)
    bounds = [v.min(0).tolist(), v.max(0).tolist()] if len(v) else None
    return {
        "path": str(path.relative_to(OUT)), "sha256": sha(path), "elements": len(d.get("elements", [])),
        "vertices": vertex_count, "faces": face_count, "triangles_when_fanned_in_stored_order": triangle_count,
        "edges_tested": edge_count, "max_uv_edge_error_px": max_edge_error_px, "uv_density_tolerance_px": 1e-5,
        "worst_uv_edge": worst_uv, "nonfinite_faces": nonfinite_count, "degenerate_fan_triangles": degenerate_count,
        "nonfinite_vertices": nonfinite_vertices,
        "inconsistent_fan_windings": winding_failures, "nonplanar_polygons": nonplanar_count,
        "duplicate_faces": duplicate_faces, "duplicate_fan_triangles": duplicate_triangles,
        "duplicate_scope": "Same vertex sets after 1e-7m coordinate rounding, orientation independent. Partial coplanar intersections are not counted by this check.",
        "max_polygon_planarity_error_m": max_planarity_error_m, "bounds_world_m": bounds,
        "world_origin_m": origin.tolist(), "mesh_groups": group_records,
        "textures": texture_records, "errors_count": len(errors), "errors_first_30": errors[:30],
        "texture_error_count": sum(e["kind"] in {"texture_not_embedded", "texture_decode", "texture_dimension", "external_repeat_differs", "native_tile_differs", "missing_vertex_uv_or_texture"} for e in errors),
        "uv_error_count": sum(e["kind"] == "uv_edge_density" for e in errors),
        "warnings": warnings, "pass": not errors,
    }, np.asarray(upper_triangles)


def support_check(new_triangles):
    route = np.genfromtxt(SOURCE/"route.csv", delimiter=",", names=True)
    old = np.load(SOURCE/"basin.npz")["corners"].astype(float)
    new = np.load(OUT/"models/futaiwa-surface.npz")["corners"].astype(float)
    bb_min = new_triangles[:, :, [0, 2]].min(1)
    bb_max = new_triangles[:, :, [0, 2]].max(1)
    rows = []
    for i, point in enumerate(route):
        x, z = float(point["x"]), float(point["z"])
        a, b = surface_support(old, x, z), surface_support(new, x, z)
        qa, qb = quantized_support(old, x, z), quantized_support(new, x, z)
        select = ((bb_max >= np.array([x-.3, z-.3])) & (bb_min <= np.array([x+.3, z+.3]))).all(1)
        bb = max(clipped_highest(t, x, z) for t in new_triangles[select])
        rows.append({"index_0based": i, "s_m": float(point["s"]), "x_m": x, "z_m": z,
                     "csv_support_y_m": float(point["support_y"]), "old_clipped_y_m": a,
                     "new_clipped_y_m": b, "bbmodel_clipped_y_m": bb,
                     "new_minus_old_m": b-a, "old_minus_csv_m": a-float(point["support_y"]),
                     "bbmodel_minus_surface_m": bb-b,
                     "old_32x256_y_m": qa, "new_32x256_y_m": qb,
                     "quantized_new_minus_old_m": qb-qa, "quantized_minus_exact_m": qb-b})
    maxima = {}
    for key in ["new_minus_old_m", "old_minus_csv_m", "bbmodel_minus_surface_m", "quantized_new_minus_old_m", "quantized_minus_exact_m"]:
        row = max(rows, key=lambda r: abs(r[key]))
        maxima[key] = {"absolute_max_m": abs(row[key]), "signed_value_m": row[key],
                       "index_0based": row["index_0based"], "x_m": row["x_m"], "z_m": row["z_m"]}
    return {"method": "Clip all triangles intersecting each world-aligned 0.60m square, then maximize interpolated Y.",
            "points": len(rows), "length_m": float(route["s"][-1]), "footprint_m": [.60, .60],
            "all_new_npz_equal_old": all(r["new_minus_old_m"] == 0 for r in rows),
            "all_new_quantized_equal_old": all(r["quantized_new_minus_old_m"] == 0 for r in rows),
            "all_bbmodel_equal_new_surface_within_1e_7_m": all(abs(r["bbmodel_minus_surface_m"]) <= 1e-7 for r in rows),
            "maxima": maxima, "points_data": rows,
            "quantization": {"horizontal_m": 1/32, "vertical_m": 1/256,
                             "reference": "tools/futaiwa/check_collision.py; midpoint height, floor(y*256+.5)/256",
                             "scope": "Off-line historical numerical approximation; not game collision execution.",
                             "footprint_selection": "positive-overlap 1/32m subcolumns"},
            "limits": "305 saved points only; continuous walking, foot pose, runtime collision and foot floating remain untested."}


def named_site_check(site):
    """Read every named top from the saved BBMODEL and compare its NPZ corners."""
    candidates = [OUT/"models"/(site+"-v2-surface.npz"), OUT/"models"/(site+"-surface.npz")]
    source = next(p for p in candidates if p.exists())
    data = np.load(source, allow_pickle=False)
    corners = data["corners"]
    region_key = next((k for k in ("region", "surface_group") if k in data.files), None)
    regions = data[region_key] if region_key else None
    model_path = OUT/"models"/(site+"-r1.bbmodel")
    doc = json.loads(model_path.read_text())
    origin = np.asarray(doc["unhandled_root_fields"]["world_origin_m"], float)
    seen = Counter()
    problems, max_y_error, top_faces = [], 0.0, 0
    registered_groups = set()
    corner_index = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (1, 1): 3}
    for e in doc["elements"]:
        if "--top--" not in e["name"]:
            continue
        group_name = e["name"].split("--top--")[0].removeprefix(site+"--")
        registered_groups.add(group_name)
        for face_id, f in e["faces"].items():
            p = np.array([e["vertices"][k] for k in f["vertices"]], float)/16+origin
            top_faces += 1
            if len(p) != 3:
                problems.append({"kind": "top_not_triangle", "element": e["name"], "face": face_id})
                continue
            xz = p[:, [0, 2]]
            rounded = np.rint(xz).astype(int)
            if np.max(np.abs(xz-rounded)) > 1e-7:
                problems.append({"kind": "top_outside_metre_grid", "element": e["name"], "face": face_id})
                continue
            x, z = rounded.min(0)
            offsets = {tuple(k) for k in rounded-np.array([x, z])}
            diag = 0 if offsets == {(0, 0), (0, 1), (1, 1)} else 1 if offsets == {(0, 0), (1, 0), (1, 1)} else -1
            if diag == -1 or not (0 <= z < corners.shape[0] and 0 <= x < corners.shape[1]):
                problems.append({"kind": "unrecognized_top_cell", "element": e["name"], "face": face_id})
                continue
            seen[(int(x), int(z), diag)] += 1
            if regions is not None and group_name != str(regions[z, x]):
                problems.append({"kind": "named_region_mismatch", "element": e["name"], "face": face_id,
                                 "npz_region": str(regions[z, x]), "cell_xz": [int(x), int(z)]})
            for point, (ix, iz) in zip(p, rounded):
                delta = abs(point[1]-float(corners[z, x, corner_index[(int(ix-x), int(iz-z))]]))
                max_y_error = max(max_y_error, delta)
    missing = sum(seen[(x, z, d)] == 0 for z in range(corners.shape[0]) for x in range(corners.shape[1]) for d in (0, 1))
    repeated = sum(max(0, value-1) for value in seen.values())
    if missing or repeated:
        problems.append({"kind": "top_coverage", "missing_triangles": missing, "repeated_triangles": repeated})
    if max_y_error > 1e-7:
        problems.append({"kind": "top_y_mismatch", "max_error_m": max_y_error})
    if regions is None:
        problems.append({"kind": "named_region_array_missing"})
    finite = bool(np.isfinite(corners).all())
    if not finite:
        problems.append({"kind": "nonfinite_surface"})
    return {"site": site, "model_path": str(model_path.relative_to(OUT)), "model_sha256": sha(model_path),
            "surface_path": str(source.relative_to(OUT)), "surface_sha256": sha(source),
            "world_origin_m": origin.tolist(), "surface_shape": list(corners.shape), "region_array": region_key,
            "named_groups": sorted(registered_groups), "top_faces": top_faces,
            "expected_top_triangles": int(corners.shape[0]*corners.shape[1]*2),
            "missing_top_triangles": missing, "repeated_top_triangles": repeated,
            "max_top_height_error_m": max_y_error, "finite_surface": finite,
            "errors_count": len(problems), "errors_first_30": problems[:30], "pass": not problems}


def solid_volume(element, origin):
    """Signed tetrahedral volume, evaluated independently from stored QA metadata."""
    volume = 0.0
    for f in element["faces"].values():
        p = np.array([element["vertices"][k] for k in f["vertices"]], float)/16+origin
        for k in range(1, len(p)-1):
            volume += float(np.dot(p[0], np.cross(p[k], p[k+1])))/6
    return abs(volume)


def cycle_checks():
    ledger_path = OUT/"material-cycle.json"
    ledger = json.loads(ledger_path.read_text())
    ledger_hash = sha(ledger_path)
    records, models, transactions, reentry = [], [], [], []
    for material in ledger["materials"]:
        mid = material["material_id"]
        stored = {}
        for state in material["states"]:
            sid = state["state_id"]
            path = OUT/"models"/("cycle-"+mid+"-"+sid+".bbmodel")
            generic, _ = model_check(path)
            models.append(generic)
            doc = json.loads(path.read_text())
            stored[sid] = doc
            meta = doc["unhandled_root_fields"]
            origin = np.array(meta["world_origin_m"], float)
            elements = {e["name"]: e for e in doc["elements"]}
            ground_element = elements[mid+"--source-ground"]
            ground_v = solid_volume(ground_element, origin)
            pile_v = sum(solid_volume(e, origin) for e in doc["elements"] if "--loose-pile" in e["name"])
            expected_ground = (1 if sid == "before" else .5)+state["backfill_volume_m3"]
            ground_vertices = np.array(list(ground_element["vertices"].values()), float)/16+origin
            top_y = float(ground_vertices[:, 1].max())
            actual_q = {k: int(v) for k, v in meta["dry_solids_mg"].items()}
            expected_q = {k: int(v) for k, v in state["balances_mg"].items()}
            quantity_error = sum(actual_q.values())-int(material["initial_dry_solids_mg"])
            issues = []
            if actual_q != expected_q or quantity_error:
                issues.append("quantity")
            if meta["source_ledger_sha256"] != ledger_hash:
                issues.append("source_ledger_hash")
            if meta["material_id"] != mid or meta["state_id"] != sid:
                issues.append("material_or_state_identity")
            if len({meta["view_revision"], meta["collision_revision"], meta["support_revision"]}) != 1:
                issues.append("view_collision_support_revision")
            if not meta.get("container_excluded_from_ledger"):
                issues.append("container_wrongly_counted")
            volume_error = max(abs(ground_v-expected_ground), abs(pile_v-state["loose_pile_volume_m3"]))
            if volume_error > 1e-6:
                issues.append("geometric_volume")
            if abs(top_y-state["surface_y_in_test_column_m"]) > 1e-7:
                issues.append("geometric_top")
            records.append({"material_id": mid, "state_id": sid, "path": str(path.relative_to(OUT)),
                            "sha256": sha(path), "ledger_sha256": meta["source_ledger_sha256"],
                            "balances_mg": meta["dry_solids_mg"], "quantity_error_mg": str(quantity_error),
                            "original_plus_fill_model_volume_m3": ground_v, "expected_ground_volume_m3": expected_ground,
                            "loose_model_volume_m3": pile_v, "expected_loose_volume_m3": state["loose_pile_volume_m3"],
                            "max_volume_error_m3": volume_error, "model_surface_y_m": top_y,
                            "surface_error_m": top_y-state["surface_y_in_test_column_m"],
                            "geometry_sha256": hashlib.sha256(json.dumps(doc["elements"], sort_keys=True).encode()).hexdigest(),
                            "issues": issues, "pass": not issues and generic["pass"]})
        for i, operation in enumerate(material["transactions"]):
            before = dict(material["states"][i]["balances_mg"])
            after = {k: int(v) for k, v in before.items()}
            after[operation["from"]] -= int(operation["quantity_mg"])
            after[operation["to"]] += int(operation["quantity_mg"])
            expected = {k: int(v) for k, v in material["states"][i+1]["balances_mg"].items()}
            transactions.append({"id": operation["id"], "pass": after == expected and min(after.values()) >= 0})
        reentry.append({"material_id": mid,
                        "geometry_identical": stored["backfilled"]["elements"] == stored["reentered"]["elements"],
                        "textures_identical": stored["backfilled"]["textures"] == stored["reentered"]["textures"],
                        "balances_identical": stored["backfilled"]["unhandled_root_fields"]["dry_solids_mg"] == stored["reentered"]["unhandled_root_fields"]["dry_solids_mg"],
                        "camera_identical_all_five": all(stored["before"]["unhandled_root_fields"]["camera"] == item["unhandled_root_fields"]["camera"] for item in stored.values()),
                        "scope": "Expected reentry state only; no Minecraft save/load or server operation."})
    passed = (all(r["pass"] for r in records) and all(t["pass"] for t in transactions)
              and all(r["geometry_identical"] and r["textures_identical"] and r["balances_identical"] and r["camera_identical_all_five"] for r in reentry))
    return {"ledger_path": "material-cycle.json", "ledger_sha256": ledger_hash,
            "states_checked": len(records), "transactions_checked": len(transactions),
            "quantity_error_mg": str(max(abs(int(r["quantity_error_mg"])) for r in records)),
            "max_volume_error_m3": max(r["max_volume_error_m3"] for r in records),
            "states": records, "transactions": transactions, "expected_reentry": reentry, "pass": passed,
            "scope": "Independent readback of saved design meshes and candidate integer-mg ledger. No runtime implementation or save/reentry test."}, models


def model_fingerprint(report):
    return [(r["path"], r["sha256"]) for r in report.get("models", [])]


def main():
    records = []
    terrain_triangles = None
    for name in MODEL_NAMES:
        record, triangles = model_check(OUT/"models"/(name+".bbmodel"))
        records.append(record)
        if name == "futaiwa-r1":
            terrain_triangles = triangles
    support = support_check(terrain_triangles)
    sites = [named_site_check(site) for site in ("estuary", "coast", "volcano")]
    cycles, cycle_models = cycle_checks()
    records.extend(cycle_models)
    unchanged_paths = ["docs/progress/09.1-01", "docs/progress/09.1-02"]
    changed = subprocess.check_output(["git", "diff", "--name-only", BASELINE, "--", *unchanged_paths], cwd=REPO, text=True).splitlines()
    renderer = REPO/"docs/experience-design/owner-reviews/supplement/d01-blockbench/render-review.py"
    renderer_text = renderer.read_text()
    cyclic_renderer = "ids=f['vertices']" in renderer_text and "chunks.append(a[[0,k,k+1]])" in renderer_text
    success = (all(r["pass"] for r in records) and support["all_new_npz_equal_old"]
               and support["all_new_quantized_equal_old"] and support["all_bbmodel_equal_new_surface_within_1e_7_m"]
               and all(s["pass"] for s in sites) and cycles["pass"] and not changed and cyclic_renderer)
    report = {"version": "P01-R1-20261210", "checked_at_jst": datetime.now(timezone(timedelta(hours=9))).isoformat(),
              "kind": "saved design model verification", "Minecraft_runtime_test": "未実施", "adoption": "候補・未採用",
              "baseline_commit": BASELINE, "validator_sha256": sha(Path(__file__)),
              "source_basin_sha256": sha(SOURCE/"basin.npz"), "source_route_sha256": sha(SOURCE/"route.csv"),
              "new_surface_sha256": sha(OUT/"models/futaiwa-surface.npz"),
              "models": records, "support": support, "named_site_surfaces": sites, "material_cycles": cycles,
              "renderer_face_order": {"source": str(renderer.relative_to(REPO)), "sha256": sha(renderer),
                                      "stored_vertices_order_then_fan": cyclic_renderer,
                                      "note": "Model polygons independently checked for nondegeneracy, coplanarity and consistent fan orientation. This is not Blockbench UI verification."},
              "accepted_inputs_diff": {"compared_to": BASELINE, "paths": unchanged_paths, "modified_paths": changed,
                                       "all_unchanged": not changed},
              "scope_exclusions": ["continuous gameplay",
                                   "Blockbench application loading", "visual quality or adoption", "120 FPS", "save/reentry"],
              "all_checks_pass": success}
    accepted_sources = [
        "docs/progress/09.1-01/futaiwa/terrain/basin.npz",
        "docs/progress/09.1-01/futaiwa/terrain/route.csv",
        "docs/progress/09.1-02/futaiwa/foot/wood/model/foot.npy",
        "docs/progress/09.1-02/futaiwa/meadow/Futaiwa-Meadow-Design.md",
        "docs/progress/09.1-02/futaiwa/foot/Futaiwa-Foot-Design.md",
    ]
    report["accepted_input_files"] = [{"path": p, "sha256": sha(REPO/p)} for p in accepted_sources]
    report["artifact_table"] = [{"path": r["path"], "sha256": r["sha256"], "faces": r["faces"],
                                 "duplicate_faces": r["duplicate_faces"], "duplicate_triangles": r["duplicate_fan_triangles"],
                                 "winding_failures": r["inconsistent_fan_windings"], "nonfinite": r["nonfinite_faces"]+r["nonfinite_vertices"],
                                 "uv_max_error_px": r["max_uv_edge_error_px"], "embedded_textures": len(r["textures"]),
                                 "pass": r["pass"]} for r in records]
    report["verification_matrix"] = [
        {"check": "25 saved models", "pass": all(r["pass"] for r in records), "count": len(records),
         "manifest_hash": hashlib.sha256(json.dumps(model_fingerprint(report)).encode()).hexdigest()},
        {"check": "same-position duplicate faces / fan triangles", "pass": all(r["duplicate_faces"] == r["duplicate_fan_triangles"] == 0 for r in records),
         "faces": sum(r["duplicate_faces"] for r in records), "triangles": sum(r["duplicate_fan_triangles"] for r in records)},
        {"check": "stored cyclic face order / finite / nondegenerate / planar", "pass": all(r["inconsistent_fan_windings"] == r["nonfinite_faces"] == r["nonfinite_vertices"] == r["degenerate_fan_triangles"] == r["nonplanar_polygons"] == 0 for r in records)},
        {"check": "16px/m edge density and embedded PNG readback", "pass": all(r["uv_error_count"] == r["texture_error_count"] == 0 for r in records),
         "max_uv_error_px": max(r["max_uv_edge_error_px"] for r in records), "texture_records": sum(len(r["textures"]) for r in records)},
        {"check": "3 named landscapes / all top cells", "pass": all(s["pass"] for s in sites),
         "top_triangles": sum(s["top_faces"] for s in sites), "max_height_error_m": max(s["max_top_height_error_m"] for s in sites)},
        {"check": "305 support squares / existing quantized approximation", "pass": support["all_new_npz_equal_old"] and support["all_new_quantized_equal_old"],
         "new_minus_old_m": support["maxima"]["new_minus_old_m"]["absolute_max_m"],
         "inherited_csv_error_m": support["maxima"]["old_minus_csv_m"]["absolute_max_m"],
         "inherited_quantization_error_m": support["maxima"]["quantized_minus_exact_m"]["absolute_max_m"]},
        {"check": "accepted source files unchanged", "pass": not changed, "baseline_commit": BASELINE,
         "basin_sha256": report["source_basin_sha256"], "route_sha256": report["source_route_sha256"]},
        {"check": "20 material states / 12 transfers / actual specimen volumes", "pass": cycles["pass"],
         "quantity_error_mg": cycles["quantity_error_mg"], "volume_error_m3": cycles["max_volume_error_m3"], "ledger_sha256": cycles["ledger_sha256"]},
        {"check": "4 reentry expectations", "pass": cycles["pass"], "runtime_test": "未実施"},
    ]
    output_path = OUT/"model-validation.json"
    history = []
    if output_path.exists():
        previous = json.loads(output_path.read_text())
        history = previous.get("superseded_candidates", [])
        if model_fingerprint(previous) != model_fingerprint(report):
            previous = {k: v for k, v in previous.items() if k != "superseded_candidates"}
            previous["history_status"] = "過去の候補の検査結果。現原本の合否ではない。"
            history.append(previous)
    report["superseded_candidates"] = history
    output_path.write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"models": [{"path": r["path"], "faces": r["faces"], "errors": r["errors_count"],
                                  "max_uv_edge_error_px": r["max_uv_edge_error_px"]} for r in records],
                      "support_maxima": support["maxima"], "accepted_inputs_unchanged": not changed,
                      "named_site_surfaces": [{"site": s["site"], "errors": s["errors_count"], "top_faces": s["top_faces"], "max_height_error_m": s["max_top_height_error_m"]} for s in sites],
                      "material_cycles": {"pass": cycles["pass"], "states": cycles["states_checked"], "max_volume_error_m3": cycles["max_volume_error_m3"]},
                      "all_checks_pass": success}, ensure_ascii=False, indent=2))
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
