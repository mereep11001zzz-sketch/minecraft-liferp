"""Build D01 editable vegetation comparisons from explicit square branch architecture.

Design assets only. This does not build, start, or modify the Minecraft mod.
All positions in architecture.json are metres. BBMODEL stores 16 units/metre.
"""
from pathlib import Path
import argparse
import base64
import hashlib
import io
import json
import uuid

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[5]
DESIGN = REPO / "docs/experience-design"
FOOT = REPO / "docs/progress/09.1-02/futaiwa/foot/wood/model/foot.npy"
INTERVAL = FOOT.with_name("interval.json")
FOOT_SHA = "a8b2e585795a11cfa2a8ca0093ae26d035a40741632b1f3708b2914bd3ed783b"
SOURCES = {
    "pine": DESIGN / "review-sources/tree-revision/T076-121.bbmodel",
    "alder": DESIGN / "review-sources/tree-revision/T061-094.bbmodel",
    "coast": DESIGN / "owner-reviews/supplement/d01-ridge-shore/coast127.bbmodel",
}
MASS_WINDOWS = {}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def stable(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "liferp/d01-blockbench/flora/" + name))


def unit(v):
    v = np.asarray(v, dtype=float)
    return v / np.linalg.norm(v)


def basis(a, b):
    axis = unit(np.asarray(b) - a)
    across = np.cross(axis, [0, 1, 0])
    if np.linalg.norm(across) < .01:
        across = np.array([1., 0, 0])
    across = unit(across)
    other = np.cross(axis, across)
    return axis, across, other


def mesh(name):
    return {"name": name, "type": "mesh", "uuid": stable(name),
            "origin": [0, 0, 0], "rotation": [0, 0, 0], "shading": "flat",
            "visibility": True, "locked": False, "vertices": {}, "faces": {}}


def add_face(m, points, texture=0, uv=None):
    points = np.asarray(points, dtype=float)
    ids = [str(len(m["vertices"]) + i) for i in range(len(points))]
    m["vertices"].update({key: (p * 16).tolist() for key, p in zip(ids, points)})
    if uv is None:
        along = unit(points[1] - points[0])
        normal = unit(np.cross(points[1] - points[0], points[-1] - points[0]))
        across = np.cross(normal, along)
        uv = np.c_[(points-points[0]) @ along, (points-points[0]) @ across] * 16
        uv -= np.min(uv, axis=0)
    m["faces"][str(len(m["faces"]))] = {
        "vertices": ids, "uv": {key: np.asarray(p).tolist() for key, p in zip(ids, uv)},
        "texture": texture,
    }


def box_beam(name, start, end, width, texture=0, first_ring=None):
    """One closed four-sided prism; no radial cylinders or curved-ring chains."""
    start, end = np.asarray(start, float), np.asarray(end, float)
    _, right, back = basis(start, end)
    offsets = np.array([-right-back, right-back, right+back, -right+back]) * width / 2
    lo = start + offsets if first_ring is None else np.asarray(first_ring)
    hi = end + offsets
    if first_ring is not None:
        signs = np.sign(np.asarray(first_ring)[:,[0,2]]-np.mean(first_ring,axis=0)[[0,2]])
        hi = np.array([[end[0]+s[0]*width/2,end[1],end[2]+s[1]*width/2] for s in signs])
    m = mesh(name)
    for k in range(4):
        j = (k+1) % 4
        add_face(m, [lo[k], lo[j], hi[j], hi[k]], texture)
    if first_ring is None:
        add_face(m, lo[::-1], texture)
    add_face(m, hi, texture)
    return m


def leaf_plane(name, tip, direction, roll, window, texture=1):
    u0, v0, u1, v1 = window
    axis = unit(direction)
    right = np.cross(axis, [0, 1, 0])
    if np.linalg.norm(right) < .05:
        right = np.cross(axis, [0, 0, 1])
    right = unit(right)
    right = right*np.cos(roll) + np.cross(axis, right)*np.sin(roll)
    width, length = (u1-u0)/16, (v1-v0)/16
    # Centre of the fully opaque base texel coincides with the branch endpoint.
    base = np.asarray(tip) - axis / 32
    points = [base-right*width/2, base+right*width/2,
              base+right*width/2+axis*length, base-right*width/2+axis*length]
    m = mesh(name)
    add_face(m, points, texture, [[u0,v1],[u1,v1],[u1,v0],[u0,v0]])
    return m


def leaf_mass(name, center, dimensions, texture=2, kind="pine", pattern=0, direction=None):
    center, size = np.asarray(center), np.asarray(dimensions)
    points = np.array([[x,y,z] for y in (-.5,.5) for z in (-.5,.5) for x in (-.5,.5)]) * size + center
    if direction is not None:
        along,right,normal=basis([0,0,0],direction)
        orientation=np.column_stack([right,normal,along])
        points=(points-center)@orientation.T+center
    m = mesh(name)
    for side,ids in enumerate([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]]):
        p=points[ids]
        along=unit(p[1]-p[0]); normal=unit(np.cross(p[1]-p[0],p[-1]-p[0]));across=np.cross(normal,along)
        uv=np.c_[(p-p[0])@along,(p-p[0])@across]*16
        uv-=uv.min(0)
        width,height=np.rint(uv.max(0)).astype(int)
        key=f"{width}x{height}-mask{(pattern+side)%3}"
        registry=MASS_WINDOWS.setdefault(kind,{})
        if key not in registry:
            i=len(registry)
            if i>=64:raise ValueError('Crown texture atlas capacity')
            registry[key]={"uv_origin":[(i%8)*32+1,(i//8)*32+1],"width":int(width),"height":int(height),"pattern":(pattern+side)%3}
        uv+=registry[key]["uv_origin"]
        add_face(m,p,texture,uv)
    return m


def tex(name, size):
    return {"name": name, "id": name, "uuid": stable("texture/"+name),
            "width": size, "height": size, "uv_width": size, "uv_height": size,
            "relative_path": "../materials/"+name, "path": "../materials/"+name,
            "saved": True, "internal": False, "render_mode": "default",
            "render_sides": "double", "wrap_mode": "repeat"}


def records_for(spec):
    records, index = [], {}
    offset = np.asarray(spec.get("world_origin_m", [0,0,0]), float)
    for item in spec["branches"]:
        parent = item.get("parent")
        if parent:
            p = index[parent]
            start = np.asarray(p["start_m"]) * (1-item["t"]) + np.asarray(p["end_m"]) * item["t"]
        else:
            start = np.asarray(item["start"], float) + offset
        end = np.asarray(item["end"], float) + offset
        row = {"id": item["id"], "parent": parent, "start_m": start.tolist(),
               "end_m": end.tolist(), "width_m": item["width"],
               "leaf_hub": item.get("leaf", False)}
        if "t" in item:
            row["parent_fraction"] = item["t"]
        index[row["id"]] = row
        records.append(row)
    return records


def source_pixels(kind):
    model = json.loads(SOURCES[kind].read_text())
    return [np.asarray(Image.open(io.BytesIO(base64.b64decode(t["source"].split(",",1)[1]))).convert("RGBA")) for t in model["textures"]]


def root_original(name):
    raw = FOOT.read_bytes()
    if sha(raw) != FOOT_SHA:
        raise ValueError("Adopted J changed")
    data = np.load(FOOT, allow_pickle=False)
    m = mesh(name+"/J-adopted-root")
    for tri in data.reshape(-1,3,15):
        add_face(m, tri[:,:3], texture=3, uv=tri[:,6:8].astype(float)*64)
    return m


def create(name, spec, variant):
    records = records_for(spec)
    elements, group_items, attachment_rows, stalk_rows = [], [], [], []
    kind = spec["material"]
    # Thin branch-connected sprays are the same archived authored pixel sheet in both variants.
    # Coast uses the same pine spray sheet; coast mass retains its archived dense alpha tile.
    spray_kind = "alder" if kind == "alder" else "pine"
    pixels = source_pixels(spray_kind)[1]
    window = [32,0,43,17] if name == "ridge-pine" else [0,0,9,11]
    u0,v0,u1,v1 = window
    base_pixel = [int((u0+u1)//2), v1-1]
    if pixels[base_pixel[1],base_pixel[0],3] != 255:
        raise ValueError((name, "transparent branch attachment",base_pixel))
    if name == "ridge-pine":
        elements.append(root_original(name))
    for record_index,row in enumerate(records):
        first = json.loads(INTERVAL.read_text())["top"] if row["id"] == "J-adapter" else None
        e = box_beam(name+"/"+row["id"], row["start_m"], row["end_m"], row["width_m"], first_ring=first)
        elements.append(e)
    for record_index,row in enumerate(records):
        if not row["leaf_hub"]:
            continue
        axis, side, up = basis(row["start_m"], row["end_m"])
        tip = np.asarray(row["end_m"])
        # Four short real shoots distributed along the distal parent; no fan at one tip.
        for j, (fraction,side_weight,lift,roll) in enumerate([(.48,-.70,.20,-30),(.66,.65,.25,40),(.83,-.55,.40,15),(.98,.30,.15,70)]):
            direction = unit(axis*.55 + side*side_weight + np.array([0,lift,0]))
            stalk_start=np.asarray(row["start_m"])*(1-fraction)+tip*fraction
            stalk_end=stalk_start+direction*.1875
            stalk_id=row["id"]+f"/shoot-{j}"
            elements.append(box_beam(name+"/"+stalk_id,stalk_start,stalk_end,.0625))
            stalk_rows.append({"id":stalk_id,"parent":row["id"],"parent_fraction":fraction,
                               "start_m":stalk_start.tolist(),"end_m":stalk_end.tolist(),"width_m":.0625,"leaf_hub":False})
            plane_name = name+"/"+row["id"]+f"/spray-{j}"
            elements.append(leaf_plane(plane_name,stalk_end,direction,np.deg2rad(roll),window))
            attachment_rows.append({"leaf_element":plane_name,"parent_branch":stalk_id,
                                    "point_m":stalk_end.tolist(),"uv_opaque_texel":base_pixel,
                                    "alpha":255,"camera_facing":False})
        if variant == "mass":
            center = np.asarray(row["start_m"])*.2+tip*.8
            factors=np.array([[1.,1.,1.],[.875,1.125,.875],[1.125,.875,1.]])[record_index%3]
            dimensions=np.maximum(4,np.rint(np.array(spec["mass_dimensions"])*16*factors))/16
            elements.append(leaf_mass(name+"/"+row["id"]+"/leaf-core",center,dimensions,kind=kind,pattern=record_index%3,direction=axis))
    textures = [tex(f"flora-{kind}-bark.png",256),tex(f"flora-{spray_kind}-leaf.png",256),
                tex(f"flora-{kind}-mass.png",256),tex("flora-j-bark.png",256)]
    groups = []
    outliner = []
    for label, condition in [("01 Roots and branch structure",lambda e:"spray" not in e["name"] and "leaf-core" not in e["name"]),
                             ("02 Branch-connected leaf planes",lambda e:"spray" in e["name"]),
                             ("03 Additional crown volumes",lambda e:"leaf-core" in e["name"])]:
        selected = [e["uuid"] for e in elements if condition(e)]
        if not selected:
            continue
        gid = stable(name+"/group/"+label)
        groups.append({"name":label,"uuid":gid,"origin":[0,0,0],"rotation":[0,0,0],"visibility":True,"export":True})
        outliner.append({"uuid":gid,"isOpen":False,"children":selected})
    model = {"meta":{"format_version":"5.0","model_format":"free","box_uv":False},
             "name":name+"-"+variant,"resolution":{"width":256,"height":256},
             "elements":elements,"groups":groups,"outliner":outliner,"textures":textures,
             "unhandled_root_fields":{"status":"D01 design candidate; director acceptance pending",
                "units_per_metre":16,"coordinates":"world XYZ" if name=="ridge-pine" else "local root XYZ",
                "local_origin_m":spec.get("world_origin_m",[0,0,0]),"leaf_variant":variant,
                "skeleton_source":"architecture.json","J_source_sha256":FOOT_SHA if name=="ridge-pine" else None,
                "J_native_uv_to_pixel_units":64,"runtime_verified":False,"blockbench_ui_opened":False}}
    path = HERE/(name+"-"+variant+".bbmodel")
    path.write_text(json.dumps(model,ensure_ascii=False,separators=(",",":"))+"\n")
    points = np.array([p for e in elements for p in e["vertices"].values()])/16
    return model, {"file":path.name,"sha256":sha(path.read_bytes()),"branches":records+stalk_rows,
        "leaf_attachments":attachment_rows,"element_count":len(elements),
        "faces":sum(len(e["faces"]) for e in elements),
        "triangles":sum(len(f["vertices"])-2 for e in elements for f in e["faces"].values()),
        "bbox_m":[points.min(0).tolist(),points.max(0).tolist()],
        "dimensions_m":(points.max(0)-points.min(0)).tolist(),"materials":[t["name"] for t in textures],
        "leaf_mass_count":sum("leaf-core" in e["name"] for e in elements),
        "leaf_plane_count":len(attachment_rows),"visual_judgement":"pending"}


def verify(model, report):
    branches = {r["id"]:r for r in report["branches"]}
    joins=[]
    for row in branches.values():
        if row["parent"]:
            parent=branches[row["parent"]]
            a,b=np.array(parent["start_m"]),np.array(parent["end_m"])
            p=np.array(row["start_m"])
            line=b-a
            t=np.dot(p-a,line)/np.dot(line,line)
            error=np.linalg.norm(p-(a+line*t))
            joins.append(error)
            if error>1e-10 or not 0<=t<=1:
                raise ValueError((row["id"],"detached branch"))
    errors=[]
    for e in model["elements"]:
        if "J-adopted-root" in e["name"]:
            continue
        for face in e["faces"].values():
            ids=face["vertices"]
            pts=np.array([e["vertices"][i] for i in ids])/16
            uv=np.array([face["uv"][i] for i in ids])
            for j in range(len(ids)):
                k=(j+1)%len(ids)
                errors.append(abs(np.linalg.norm(uv[k]-uv[j])-np.linalg.norm(pts[k]-pts[j])*16))
    maximum=max(errors,default=0)
    # J adapter's non-planar inherited lower ring cannot be flattened isometrically.
    # Record it explicitly instead of changing the accepted J geometry or calling it exact.
    inherited_adapter = any("J-adapter" in e["name"] for e in model["elements"])
    if maximum>1e-6 and not inherited_adapter:
        raise ValueError((report["file"],maximum))
    result={"branch_centerline_join_max_error_m":max(joins,default=0),
            "all_branch_bases_inside_parent_centerline":True,
            "leaf_attachment_opaque_texels":len(report["leaf_attachments"]),
            "max_edge_texel_error_px":maximum,
            "inherited_J_adapter_uv_exception":inherited_adapter,
            "new_branch_cross_section_min_m":min(r["width_m"] for r in branches.values()),
            "blockbench_ui_opened":False,"visual_judgement":"pending"}
    if report["file"].startswith("ridge"):
        e=next(e for e in model["elements"] if "J-adopted-root" in e["name"])
        xyz=[];uv=[]
        for f in e["faces"].values():
            for v in f["vertices"]:
                xyz.append(np.asarray(e["vertices"][v])/16)
                uv.append(np.asarray(f["uv"][v])/64)
        original=np.load(FOOT)
        if not np.array_equal(np.array(xyz,dtype="f4"),original[:,:3]) or not np.array_equal(np.array(uv,dtype="f4"),original[:,6:8]):
            raise ValueError("J geometry or native UV changed")
        result.update({"J_source_sha256":FOOT_SHA,"J_xyz_native_uv_float32_exact":True,"J_faces":466})
    return result


def deadwood():
    m=box_beam("deadwood/fallen-trunk",[-1,-.03,0],[1.4,.22,.5],.375)
    # Two non-identical broken side branches; endpoints terminate in solid wood.
    for j,(a,b,w) in enumerate([([-.4,.032,.125],[-.6,.8,.25],.125),([.65,.14,.35],[.9,.48,-.23],.1875)]):
        branch=box_beam(f"deadwood/broken-branch-{j}",a,b,w)
        if j==0: elems=[m]
        elems.append(branch)
    # End-grain is a separate material, preserving silhouette and depth without extra rings.
    for e in elems:
        for key in list(e["faces"])[-2:]:e["faces"][key]["texture"]=1
    doc={"meta":{"format_version":"5.0","model_format":"free","box_uv":False},"name":"deadwood",
         "resolution":{"width":256,"height":256},"elements":elems,"groups":[],
         "outliner":[e["uuid"] for e in elems],"textures":[tex("flora-pine-bark.png",256),tex("flora-end-grain.png",256)],
         "unhandled_root_fields":{"units_per_metre":16,"status":"design candidate; support contact needs placed terrain","runtime_verified":False}}
    p=HERE/"deadwood.bbmodel";p.write_text(json.dumps(doc,separators=(",",":"))+"\n")


def main():
    specs=json.loads((HERE/"architecture.json").read_text())
    reports=[]
    for name,spec in specs["specimens"].items():
        pair=[]
        for variant in ("planes","mass"):
            model,report=create(name,spec,variant)
            report["verification"]=verify(model,report)
            reports.append(report);pair.append(model)
        structure=lambda d:[e for e in d["elements"] if "spray" not in e["name"] and "leaf-core" not in e["name"]]
        assert structure(pair[0])==structure(pair[1]),"Leaf comparison altered the skeleton"
    deadwood()
    (HERE/"mass-uv.json").write_text(json.dumps({"description":"Own integer-pixel crown silhouette masks; source color texels remain unchanged during local hydration","materials":MASS_WINDOWS},indent=2)+"\n")
    (HERE/"model-manifest.json").write_text(json.dumps({"models":reports,"status":"design candidates; visual review pending; runtime unverified"},ensure_ascii=False,indent=2)+"\n")
    print(json.dumps([{k:r[k] for k in ("file","element_count","triangles","dimensions_m","leaf_plane_count","leaf_mass_count")} for r in reports],indent=2))


if __name__=="__main__":main()
