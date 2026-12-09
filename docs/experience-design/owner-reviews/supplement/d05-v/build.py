"""Render the fixed lava transect and both closeups from the saved design archive."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import zipfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / "phase-02-volcanic-access-source.zip"
FONT = os.environ.get("REVIEW_FONT", "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")
SCALE = Image.Resampling.LANCZOS

def font(size):
    return ImageFont.truetype(FONT, size)

def main():
    with tempfile.TemporaryDirectory() as temp:
        temp = Path(temp)
        with zipfile.ZipFile(SOURCE) as archive:
            for name in ("volcano/study.py", "volcano/view.cpp"):
                archive.extract(name, temp)
        src = temp / "volcano"
        subprocess.run(["patch", "--batch", "-p0", "-i", str(HERE / "lava.patch")], cwd=src, check=True)
        subprocess.run(["g++","-O3","-std=c++17",str(src/"view.cpp"),"-o",str(src/"render")],check=True)
        sys.path.insert(0, str(src))
        from study import build
        states = [(1,True), (2,True), (1,False), (2,False)]
        labels = [
            ("②　冷却中", "薄い外皮が浮いて割れ、舌端と岩棚の間に暗い段が落ちる。"),
            ("③　固化・放熱後", "皺を残した面が縁で低くなり、元からある岩棚に取り付く。"),
            ("②　発光オフ", "折れた板の厚みとすき間を追う。迂回は既存の棚へ。"),
            ("③　発光オフ", "同じ割れ目が埋まり、左手前から奥の棚へ面がつながる。"),
        ]
        colors = {"paper":"#f6f5ed", "ink":"#1f3735", "sub":"#465b56"}
        w,h,cap,margin,gap=850,460,85,12,18
        page=Image.new("RGB",(w*2+gap+margin*2,(h+cap)*2+gap+margin*2),colors["paper"])
        draw=ImageDraw.Draw(page)
        for i, (stage,glow) in enumerate(states):
            name=f"edge-{stage}-{int(glow)}.ppm"
            build(stage,False,name,glow)
            x=margin+(i%2)*(w+gap);y=margin+(i//2)*(h+cap+gap)
            draw.text((x,y),labels[i][0],font=font(28),fill=colors["ink"])
            draw.text((x,y+43),labels[i][1],font=font(22),fill=colors["sub"])
            page.paste(Image.open(src/name).resize((w,h),SCALE),(x,y+cap))
        page.save(HERE/"shelf-contact.jpg",quality=94,subsampling=0,optimize=True)
        c=np.loadtxt(src/"stage1-section.csv",delimiter=",",skiprows=1)
        s=np.loadtxt(src/"stage2-section.csv",delimiter=",",skiprows=1)
        assert np.array_equal(c[:,3],s[:,3]) and np.array_equal(c[:,1],s[:,1])
        out=np.column_stack((c[:,0],c[:,1],c[:,3],c[:,2],s[:,2]))
        np.savetxt(HERE/"section-z2.csv",out,fmt=["%.4f","%.4f","%d","%.4f","%.4f"],delimiter=",",header="x_m,original_y_m,lava_footprint,cooling_surface_y_m,released_surface_y_m",comments="")
if __name__=="__main__":
    main()
