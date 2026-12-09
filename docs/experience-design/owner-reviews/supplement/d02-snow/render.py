"""Render matched snow trials and sample their field and visible triangles."""
import csv
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from zipfile import ZipFile

from PIL import Image
import plates

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parents[2] / "phase-02-nature-source.zip"
MODES = {"bare":("bare","test"), "old":("old","test"), "before":("before","test"),
         "after":("after","test"), "no_screen":("after","control")}


def build(work):
    if hashlib.sha256(ARCHIVE.read_bytes()).hexdigest() != "437125382fb2f0f3a4f7534832eba3bf15cdf9387645cf012490a1499652ceb6":
        raise ValueError("Unexpected nature archive")
    with ZipFile(ARCHIVE) as archive:
        for name in ["nature.cpp","raster-base.hpp","grasscolor.h","textures.h","cutouts.h"]:
            (work/name).write_bytes(archive.read("natural-environment/"+name))
    subprocess.run(["patch","-p0","-i",str(HERE/"snow.patch")],cwd=work,check=True)
    shutil.copy(HERE/"probes.cpp",work/"probes.cpp")
    for src,dest in [("nature.cpp","draw"),("probes.cpp","probe")]:
        subprocess.run(["g++","-std=c++17","-O3","-fopenmp",src,"-o",dest],cwd=work,check=True)
    env = dict(os.environ,OMP_NUM_THREADS=os.environ.get("OMP_NUM_THREADS","3"))
    images, evidence, profiles = {}, {}, {}
    for name,(mode,view) in MODES.items():
        stem=work/name
        subprocess.run([work/"draw","inlet",mode,view,stem],env=env,check=True)
        images[name]=Image.open(stem.with_suffix(".ppm")).convert("RGB")
        if name=="old":continue
        proc=subprocess.run([work/"probe",mode,view,work/(name+".csv")],check=True,text=True,capture_output=True)
        rows={}
        for row in csv.DictReader(proc.stdout.splitlines()):
            key=row.pop("id")
            rows[key]={k:float(v) for k,v in row.items()}
            assert rows[key]["roof"]==0 and rows[key]["within_water"]==0 and rows[key]["material"]==9
            assert rows[key]["bed_m"]==1.9375
        profiles[name]=[(float(r["z_m"]),float(r["field_mm"])) for r in csv.DictReader((work/(name+".csv")).read_text().splitlines())]
        evidence[name]=rows
    for loc in ["seam_minus","seam_edge","seam_plus"]:
        assert evidence["before"][loc]["depth_field_mm"]==evidence["after"][loc]["depth_field_mm"]==55
        assert evidence["before"][loc]["visible_material"]==evidence["after"][loc]["visible_material"]==22
        assert abs(evidence["after"][loc]["visible_height_mm"]-55)<1.e-6
        assert evidence["after"][loc]["applied_gust_delta_mm"]==0
    for mode, heights in [("before",(55,55)),("after",(10,100)),("no_screen",(55,55))]:
        assert tuple(round(evidence[mode][loc]["depth_field_mm"],5) for loc in ["open","lee"])==heights
    # The renderer stores eye, axes, FOV and air/water inputs in the same camera file.
    camera = (work/"before.cam").read_text()
    assert all((work/(name+".cam")).read_text()==camera for name in MODES)
    gain,loss,clipped = (float(v) for v in proc.stderr.strip().split(","))
    assert abs(gain-loss)<1.e-10 and clipped==0
    report={"coordinates":"metres; +Z downwind; mm relative to underlying bed",
            "camera_and_air":camera.splitlines(),"modes":evidence,"gain_m3":gain,"loss_m3":loss,"clipped":int(clipped)}
    (HERE/"measurements.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    plates.draw(images,evidence,profiles,HERE)


if __name__=="__main__":
    with tempfile.TemporaryDirectory() as temp:
        build(Path(temp))
