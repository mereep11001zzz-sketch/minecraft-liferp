"""Recreate the accepted Futaiwa atlas locally. Minecraft source pixels are never distributed."""
from pathlib import Path
from zipfile import ZipFile
from tempfile import TemporaryDirectory
import argparse
import hashlib
import json
import os
import shutil
from urllib.request import urlopen

import numpy as np

import artwork, boundaries, ecology_floor, end_grain, floor7, form_palette
import ground_materials, ground_style, palette_c, rock_style, shaders
import split_island, surfaces, wash_fragment, wood7, wood_style

HERE = Path(__file__).resolve().parent
DONOR_JAR_URL = "https://piston-data.mojang.com/v1/objects/4e618f09a0c649dde3fdf829df443ce0b8831e65/client.jar"
DONOR_JAR_SHA1 = "4e618f09a0c649dde3fdf829df443ce0b8831e65"
GROUND_ATLAS = "7e1dee216d654c5d4c280e135b77fada68d5bc6b121ee1535b05b8d7a4497a07"
GROUND_SHADER = "40b631b0d41bc90bda4d842e026016c27b21b6d8b35e8150c9e20821ef9bfb26"
WOODY_ALPHA = "81331f7eb426c1f7f615de986f016a24240975e2e4c4a8f23ab8b8a737bb567d"
C_MATERIAL_SHA = "c7c347cb15c214540caecb422c68d80312835c06a4e5efb1ea4ba092ab64550d"
REQUIRED_BASE = {8,9,10,11,12,13,15,17,23,24,25,30,*range(40,52),*range(188,192)}
SHADER_BARK = tuple(range(176,185))
SHADER_FIELDS = (*range(32,40),53,*range(64,176),*range(192,204))
CUTOUT_DIRECT = (11,12,13,23,24,25)
CUTOUT_FACE = (15,17)

def digest(value):
    if isinstance(value, str):
        value = value.encode("utf-8")
    return hashlib.sha256(memoryview(np.ascontiguousarray(value)).cast("B") if isinstance(value,np.ndarray) else value).hexdigest()

def check(label, value, expected):
    actual = digest(value)
    if actual != expected:
        raise ValueError(f"{label}: {actual} != {expected}")
    return actual

def create(block):
    atlas=surfaces.textures()
    atlas[5]=rock_style.bedding_tile()
    atlas=artwork.artwork(wood_style.apply_layers(ground_style.apply_layers(atlas),block))
    atlas=ecology_floor.apply_atlas(atlas,HERE)
    atlas=form_palette.apply_atlas(atlas)
    atlas[30]=end_grain.end_grain()
    atlas=ground_materials.apply_atlas(palette_c.apply_atlas(atlas,block),block)
    frag=rock_style.fragment_shader(shaders.FRAG)
    frag=ground_style.apply_fragment(wash_fragment.gravel_fragment(split_island.apply(frag)))
    frag=frag.replace("mat>=15","(mat>=15 && mat<=20)")
    depth=shaders.DEPTH.replace("mat>=15","(mat>=15 && mat<=20)")
    frag=boundaries.apply_fragment(ground_materials.apply_fragment(palette_c.apply_fragment(ecology_floor.apply_fragment(frag))))
    atlas=boundaries.add_fields(atlas,HERE/"edge-fields.npz")
    check("archived pre-F7 ground RGBA",atlas,GROUND_ATLAS)
    check("archived pre-F7 ground fragment",frag,GROUND_SHADER)
    atlas=wood7.apply_atlas(atlas,block)
    frag=wood7.apply_fragment(frag)
    atlas=floor7.apply_atlas(atlas)
    frag=floor7.apply_fragment(frag)
    depth=floor7.apply_depth(depth)
    check("archived woody cutout alpha",atlas[[8,9,10,11,12,13,23,24,25],:,:,3],WOODY_ALPHA)
    return atlas,frag,depth

def run(client,c_atlas,out):
    with client.open("rb") as fp:
        if hashlib.file_digest(fp,"sha1").hexdigest()!=DONOR_JAR_SHA1:
            raise ValueError("Provide the original Minecraft Java 26.1.2 client JAR, not a modded or installer JAR")
    names=set(json.loads((HERE/"reference-hashes.json").read_text()))|set(json.loads((HERE/"pigment-inputs.json").read_text()))
    with TemporaryDirectory() as temp, ZipFile(client) as jar:
        for name in sorted(names):
            (Path(temp)/(name+".png")).write_bytes(jar.read(f"assets/minecraft/textures/block/{name}.png"))
        forest,frag,depth=create(Path(temp))
    c_layers=np.load(c_atlas,allow_pickle=False)
    if c_layers.dtype!=np.uint8 or c_layers.shape!=(11,64,64,4):
        raise ValueError("Run prepare_meadow.py first and use its verified plant-rgba.npy")
    check("C tiles 205-215 RGBA",c_layers,C_MATERIAL_SHA)
    atlas=np.zeros((216,64,64,4),"u1")
    atlas[:len(forest)]=forest
    atlas[205:216]=c_layers
    ids=sorted(REQUIRED_BASE | set(range(205,216)))
    for i in ids+list(SHADER_BARK):
        if not np.any(atlas[i,:,:,3]):
            raise ValueError(f"Used material {i} has no visible pixels")
    out.mkdir(parents=True,exist_ok=False)
    np.save(out/"atlas.npy",atlas,allow_pickle=False)
    (out/"forest.frag").write_text(frag,encoding="utf-8",newline="\n")
    (out/"forest.depth.glsl").write_text(depth,encoding="utf-8",newline="\n")
    (out/"forest.vert").write_text(rock_style.vertex_shader(shaders.VERT),encoding="utf-8",newline="\n")
    expected=json.loads((HERE/"expected.json").read_text())
    check("complete 216-layer RGBA",atlas,expected["atlas_rgba_sha256"])
    check("forest fragment",frag,expected["fragment_sha256"])
    check("forest depth",depth,expected["depth_sha256"])
    report={"scope":"Offline adopted atlas and source shaders, not yet runtime packed",
            "client_jar_sha1":DONOR_JAR_SHA1,"pre_f7_ground_atlas":GROUND_ATLAS,"pre_f7_ground_shader":GROUND_SHADER,
            "woody_cutout_alpha":WOODY_ALPHA,"new_c_materials":C_MATERIAL_SHA,"atlas_rgba_sha256":digest(atlas),
            "fragment_sha256":digest(frag),"depth_sha256":digest(depth),
            "geometry_material_ids":ids,"bark_shader_overlay_ids":SHADER_BARK,"spatial_field_ids":SHADER_FIELDS,
            "uv_cutout_ids":CUTOUT_DIRECT,"face_grid_cutout_ids":CUTOUT_FACE,
            "rgba_sha256_by_used_material":{str(i):digest(atlas[i]) for i in sorted(set(ids)|set(SHADER_BARK)|set(SHADER_FIELDS))}}
    (out/"verification.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"Verified archived source and {len(ids)} used material IDs; RGBA SHA-256 {report['atlas_rgba_sha256']}")

def find_client_jar():
    roots=[Path.home()/".minecraft", Path.home()/"Library/Application Support/minecraft"]
    if os.environ.get("APPDATA"):
        roots.insert(0,Path(os.environ["APPDATA"])/".minecraft")
    for root in roots:
        candidate=root/"versions/26.1.2/26.1.2.jar"
        if candidate.is_file():
            with candidate.open("rb") as src:
                if hashlib.file_digest(src,"sha1").hexdigest()==DONOR_JAR_SHA1:
                    return candidate
    return None

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client-jar",type=Path,help="Use an existing official 26.1.2 JAR")
    parser.add_argument("--c-atlas",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    a=parser.parse_args()
    client=a.client_jar or find_client_jar()
    if client:
        run(client,a.c_atlas,a.out)
    else:
        # Read only the exact official dependency; never ship the source pixels.
        with TemporaryDirectory() as temp:
            client=Path(temp)/"client.jar"
            with urlopen(DONOR_JAR_URL,timeout=60) as src, client.open("wb") as dst:
                shutil.copyfileobj(src,dst)
            run(client,a.c_atlas,a.out)
