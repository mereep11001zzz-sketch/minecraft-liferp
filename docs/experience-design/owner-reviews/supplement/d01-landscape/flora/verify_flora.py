"""Reload saved models, inspect source retention, leaf attachment, UV and tilt."""
import base64
import hashlib
import io
import json
from pathlib import Path

import numpy as np
from PIL import Image

from build_flora import source_model

HERE = Path(__file__).resolve().parent


def wood_triangles(model):
    result = set()
    for mesh in model["elements"]:
        for polygon in mesh["faces"].values():
            if polygon["texture"] != 0:
                continue
            ids = polygon["vertices"]
            for j in range(1, len(ids)-1):
                points = [mesh["vertices"][v] for v in (ids[0],ids[j],ids[j+1])]
                result.add(tuple(sorted(tuple(np.round(p,6)) for p in points)))
    return result


def check(name, bark):
    path = HERE/(name+".bbmodel")
    model = json.loads(path.read_text())
    source_path, source = source_model(bark)
    assert model["textures"] == source["textures"]
    leaf_tex = np.asarray(Image.open(io.BytesIO(base64.b64decode(model["textures"][1]["source"].split(",",1)[1]))).convert("RGBA"))
    densities, tilts = [], []
    triangles = 0
    leaves = 0
    for mesh in model["elements"]:
        for polygon in mesh["faces"].values():
            ids = polygon["vertices"]
            points = np.array([mesh["vertices"][v] for v in ids])/16
            uv = np.array([polygon["uv"][v] for v in ids])
            assert np.isfinite(points).all() and np.isfinite(uv).all()
            for j in range(1,len(ids)-1):
                assert np.linalg.norm(np.cross(points[j]-points[0],points[j+1]-points[0]))>1e-9
                triangles += 1
            if polygon["texture"] != 1:
                continue
            leaves += 1
            normal=np.cross(points[1]-points[0],points[2]-points[0])
            normal/=np.linalg.norm(normal)
            assert abs(np.dot(normal,points[-1]-points[0]))<1e-6
            for a,b in ((0,1),(1,2)):
                density=np.linalg.norm(uv[b]-uv[a])/np.linalg.norm(points[b]-points[a])
                assert abs(density-16)<1e-5
                densities.append(density)
            tilts.append(float(np.rad2deg(np.arccos(abs(normal[1])))))
            root_x=int((uv[:,0].min()+uv[:,0].max())/2)
            root_y=int(uv[:,1].max())-1
            assert leaf_tex[root_y,root_x,3]>=106

    retained=wood_triangles(source)&wood_triangles(model)
    retained_root_faces=0
    if name=="ridge-pine":
        old=next(e for e in source["elements"] if e["name"].startswith("roots-trunk"))
        new=next(e for e in model["elements"] if e["name"].startswith("J-root"))
        wanted={k:f for k,f in old["faces"].items() if max(old["vertices"][v][1] for v in f["vertices"])<16}
        assert wanted==new["faces"]
        assert all(v==old["vertices"][k] for k,v in new["vertices"].items())
        retained_root_faces=len(wanted)
        assert len(retained)==retained_root_faces
    else:
        assert len(retained)==0
    return {"bbmodel_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
            "saved_texture_pixels_unchanged":True,"triangles_on_export":triangles,
            "leaf_planes":leaves,"leaf_anchor_opaque_texels":leaves,
            "leaf_uv_density_min_max": [min(densities),max(densities)],
            "leaf_plane_tilt_from_horizontal_degrees_p10_p50_p90":np.percentile(tilts,[10,50,90]).tolist(),
            "retained_source_wood_triangles":len(retained),
            "exact_J_root_faces":retained_root_faces,
            "source_model":str(source_path.relative_to(HERE.parents[3])),
            "reopened_in": "JSON reader and design rasterizer",
            "Blockbench_UI": "unverified", "Minecraft_runtime": "unverified"}


if __name__=="__main__":
    plan=json.loads((HERE/"architecture.json").read_text())
    result={n:check(n,spec["bark"]) for n,spec in plan.items() if n!="coordinates"}
    result["forest-pine"]=check("forest-pine","pine")
    (HERE/"verification.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:{n:v[n] for n in ("triangles_on_export","leaf_planes","retained_source_wood_triangles")} for k,v in result.items()}))
