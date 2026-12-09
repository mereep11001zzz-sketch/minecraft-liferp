"""Build editable D01 specimens from explicit scaffold coordinates and saved pixels."""
import base64
import copy
import hashlib
import json
import uuid
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parents[3]
SAVED = DESIGN / "review-sources/tree-revision"


def stable_id(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "liferp/d01-landscape/flora/" + name))


def unit(v):
    v = np.asarray(v, dtype=float)
    return v / np.linalg.norm(v)


def element(name):
    return {"name": name, "type": "mesh", "uuid": stable_id(name),
            "origin": [0, 0, 0], "rotation": [0, 0, 0],
            "vertices": {}, "faces": {}}


def face(mesh, points, texture=0, uv=None):
    points = np.asarray(points, dtype=float)
    ids = [format(len(mesh["vertices"]) + i, "x") for i in range(len(points))]
    mesh["vertices"].update({k: (v * 16).round(7).tolist() for k, v in zip(ids, points)})
    if uv is None:
        along = unit(points[1] - points[0])
        normal = unit(np.cross(points[1] - points[0], points[-1] - points[0]))
        across = np.cross(normal, along)
        uv = np.column_stack(((points - points[0]) @ along, (points - points[0]) @ across)) * 16
        uv -= np.floor(np.min(uv, axis=0) / 16) * 16
    mesh["faces"][format(len(mesh["faces"]), "x")] = {
        "vertices": ids, "uv": {k: v.tolist() for k, v in zip(ids, np.round(uv, 7))},
        "texture": texture}


def beam(mesh, start, end, diameter, tip, start_ring=None):
    start, end = np.array(start), np.array(end)
    axis = unit(end - start)
    right = np.cross(axis, [0, 1, 0])
    if np.linalg.norm(right) < .05:
        right = np.array([1., 0, 0])
    right = unit(right)
    back = np.cross(axis, right)
    corners = [right + back, -right + back, -right - back, right - back]
    bottom = np.array([start + c * diameter / 2 for c in corners])
    if start_ring is not None:
        bottom = np.array(start_ring)
        # Keep the saved root ring and choose the matching end corners.
        basis = bottom - bottom.mean(axis=0)
        top = np.array([end + unit(c - axis * np.dot(c, axis)) * tip / np.sqrt(2) for c in basis])
    else:
        top = np.array([end + c * tip / 2 for c in corners])
    for i in range(4):
        j = (i + 1) % 4
        face(mesh, [bottom[i], bottom[j], top[j], top[i]])
    face(mesh, bottom[::-1])
    face(mesh, top)


def continuous_limb(mesh, points, diameters, first_ring=None, upright=False):
    """Share every bend ring so adjacent sections have one continuous outline."""
    points = np.asarray(points)
    rings = []
    previous_right = None
    for i, (point, diameter) in enumerate(zip(points, diameters)):
        tangent = unit(points[min(i+1, len(points)-1)]-points[max(i-1, 0)])
        if upright:
            right, across = np.array([1.,0,0]), np.array([0.,0,1.])
        else:
            right = unit(np.cross(tangent, [0,1,.01]))
            if previous_right is not None and np.dot(previous_right,right)<0:
                right = -right
            across = np.cross(tangent,right)
        previous_right = right
        ring = np.array([point+(-right-across)*diameter/2,
                         point+(right-across)*diameter/2,
                         point+(right+across)*diameter/2,
                         point+(-right+across)*diameter/2])
        rings.append(np.array(first_ring) if i==0 and first_ring is not None else ring)
    for lower, upper in zip(rings[:-1], rings[1:]):
        for i in range(4):
            j=(i+1)%4
            face(mesh,[lower[i],lower[j],upper[j],upper[i]])
    face(mesh,rings[0][::-1])
    face(mesh,rings[-1])


def source_model(kind):
    if kind == "coast":
        path = DESIGN / "owner-reviews/supplement/d01-ridge-shore/coast127.bbmodel"
    else:
        path = SAVED / ({"pine": "T076-121", "alder": "T061-094"}[kind] + ".bbmodel")
    return path, json.loads(path.read_text())


def leaf_windows(source, kind):
    if kind == "coast":
        return [(0, 0, 16, 16)]
    windows = set()
    for mesh in source["elements"]:
        if mesh["name"].startswith("leaf-planes"):
            for polygon in mesh["faces"].values():
                uv = np.array(list(polygon["uv"].values()))
                windows.add(tuple(np.r_[uv.min(0), uv.max(0)].astype(int)))
    return sorted(windows)


def attach_leaf(mesh, base, direction, normal, window):
    u0, v0, u1, v1 = window
    length, width = (v1 - v0) / 16, (u1 - u0) / 16
    direction = unit(direction)
    right = unit(np.cross(direction, normal))
    base = np.asarray(base)
    points = [base - right * width / 2, base + right * width / 2,
              base + right * width / 2 + direction * length,
              base - right * width / 2 + direction * length]
    face(mesh, points, 1, [[u0, v1], [u1, v1], [u1, v0], [u0, v0]])


def preserved_root(source):
    old = next(e for e in source["elements"] if e["name"].startswith("roots-trunk"))
    root = copy.deepcopy(old)
    root["name"] = "J-root-saved-vertices-and-UV"
    root["faces"] = {k: f for k, f in old["faces"].items()
                     if max(old["vertices"][v][1] for v in f["vertices"]) < 16}
    keys = {v for f in root["faces"].values() for v in f["vertices"]}
    root["vertices"] = {k: v for k, v in old["vertices"].items() if k in keys}
    ring = np.array([old["vertices"][k] for k in ["1", "5", "c", "13"]]) / 16
    return root, ring


def make_model(name, spec):
    source_path, source = source_model(spec["bark"])
    root = element(name + "-roots")
    scaffold = element(name + "-trunk-main-limbs")
    branches = element(name + "-secondary-twigs")
    leaves = element(name + "-cutout-leaves")
    windows = leaf_windows(source, spec["bark"])
    if spec["kind"] == "shrub":
        windows = [w for w in windows if w[3] - w[1] == 15]
    rng = np.random.default_rng(spec["seed"])
    stems = np.array(spec["stem"])
    first_ring = None
    if name == "ridge-pine":
        root, first_ring = preserved_root(source)
    else:
        for i, end in enumerate(spec["roots"]):
            beam(root, stems[0, :3] + [0, .34, 0], end,
                 stems[0, 3] * .48, .0625)
    continuous_limb(scaffold, stems[:,:3], stems[:,3], first_ring, upright=True)

    tips = []
    starts = []
    main_angles = []
    for i, arm in enumerate(spec["arms"]):
        height, ex, ey, ez, tx, ty, tz, diameter = arm
        start = np.array([np.interp(height, stems[:, 1], stems[:, dim]) for dim in range(3)])
        elbow, end = np.array([ex, ey, ez]), np.array([tx, ty, tz])
        continuous_limb(scaffold, [start,elbow,end], [diameter,max(.0625,diameter*.65),.0625])
        axis = unit(end - elbow)
        side = unit(np.cross(axis, [0, 1, .01]))
        main_angles.append(float(np.rad2deg(np.arcsin(unit(elbow-start)[1]))))
        starts.append(start.tolist())
        counts = {"coast": [3,4,3,2,3,2,2], "pine": [4,3,5,3,4,2,3,2,2],
                  "alder": [5,3,4,3,4,2,3], "shrub": [3,2,3]}
        count = counts[spec["kind"]][i % len(counts[spec["kind"]])]
        for j, t in enumerate(sorted(rng.uniform(.23,.94,count))):
            base = elbow * (1-t) + end * t
            side_sign = (-1,1,1,-1,1)[(i+j)%5]
            lift = rng.uniform(-.16,.61) if spec["kind"] in ("coast", "pine") else rng.uniform(.12,.74)
            twig_axis = unit(axis * rng.uniform(.25,.75) + side * side_sign * rng.uniform(.38,1.0) + np.array(spec["flow"]) * .26 + [0, lift, 0])
            length = (.34 + .16 * rng.random()) if spec["kind"] == "shrub" else (.64 + .37 * rng.random())
            tip = base + twig_axis * length
            beam(branches, base - axis * .025, tip, .0625, .0625)
            tips.append((tip, twig_axis, side, i+j))
            if (i+j)%3 == 0:
                fork_base=base*.35+tip*.65
                fork_axis=unit(twig_axis*.18-side*side_sign*.82+[0,.48,0])
                fork_tip=fork_base+fork_axis*rng.uniform(.32,.58)
                beam(branches,fork_base,fork_tip,.0625,.0625)
                tips.append((fork_tip,fork_axis,side,i+j+2))
        tips.append((end, axis, side,i))
    tips.append((stems[-1, :3], unit(stems[-1, :3] - stems[-2, :3]), np.array([1., 0, 0]),99))

    for tip, axis, side, group in tips:
        count=3+(group%3)
        angles=sorted(rng.uniform(-1.22,1.22,count))
        for j, angle in enumerate(angles):
            direction = unit(axis * rng.uniform(.25,.70) + side * angle + np.array(spec["flow"]) * .27 + [0, rng.uniform(-.15,.58), 0])
            if spec["kind"] in ("alder","shrub"):
                azimuth = np.arctan2(axis[2],axis[0])+angle*1.6
                direction = unit([np.cos(azimuth),rng.uniform(-.10,.68),np.sin(azimuth)])
            normal=np.array([0.,1,0])-direction*direction[1]
            if np.linalg.norm(normal)<.1:
                normal=np.array([0.,0,1])-direction*direction[2]
            normal=unit(normal)
            roll=np.deg2rad(rng.uniform(-67,67))
            normal=normal*np.cos(roll)+np.cross(direction,normal)*np.sin(roll)
            window = windows[int(rng.integers(len(windows)))]
            attach_leaf(leaves, tip-axis*rng.uniform(.025,.18), direction, normal, window)

    elements = [e for e in [root, scaffold, branches, leaves] if e["faces"]]
    model = {"meta": {"format_version": "5.0", "model_format": "free", "box_uv": False},
             "name": name, "resolution": source["resolution"], "elements": elements,
             "outliner": [e["uuid"] for e in elements], "textures": copy.deepcopy(source["textures"])}
    (HERE / (name + ".bbmodel")).write_text(json.dumps(model, ensure_ascii=False, separators=(",", ":")) + "\n")
    pos = np.array([p for e in elements for p in e["vertices"].values()]) / 16
    return {"source": str(source_path.relative_to(DESIGN)),
            "source_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
            "new_bbox_m": [pos.min(0).tolist(), pos.max(0).tolist()],
            "main_branch_attachments_m": starts, "branch_elevation_degrees": main_angles,
            "mesh_elements": len(elements), "wood_faces": sum(len(e["faces"]) for e in elements[:-1]),
            "leaf_planes": len(leaves["faces"]), "source_texture_sha256": [hashlib.sha256(base64.b64decode(t["source"].split(",",1)[1])).hexdigest() for t in source["textures"]],
            "retained_J_root_faces": len(root["faces"]) if name == "ridge-pine" else 0,
            "leaf_uv_density_px_per_m": 16, "minimum_new_twig_diameter_m": .0625,
            "adoption": "review pending", "runtime_validation": "not run"}


def main():
    plan = json.loads((HERE / "architecture.json").read_text())
    checks = {name: make_model(name, spec) for name, spec in plan.items() if name != "coordinates"}
    forest_pine = copy.deepcopy(plan["ridge-pine"])
    forest_pine["stem"].insert(0, [0, -.22, 0, .89])
    forest_pine["roots"] = [[.9,-.14,.34],[-.87,-.16,.57],[-.44,-.19,-.9]]
    checks["forest-pine"] = make_model("forest-pine", forest_pine)
    (HERE / "model-checks.json").write_text(json.dumps(checks, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: {n: v[n] for n in ("wood_faces", "leaf_planes", "retained_J_root_faces")} for k, v in checks.items()}))


if __name__ == "__main__":
    main()
