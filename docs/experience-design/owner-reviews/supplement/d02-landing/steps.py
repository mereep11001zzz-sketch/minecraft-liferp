"""Render planted shoes on the saved inlet triangles, measure the support, and set the plate."""
import csv
import importlib.util
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from PIL import Image, ImageDraw, ImageFont
from foot_targets import project

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / "phase-02-nature-source.zip"
REGULAR = os.environ.get("REVIEW_FONT", "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
INK = "#203c36"
TEAL = "#226a73"
OCHRE = "#a75935"
PAPER = "#faf8f1"


def text(draw, at, label, size, color=INK, bold=False, anchor="la"):
    draw.text(at, label, fill=color, anchor=anchor,
              font=ImageFont.truetype(BOLD if bold else REGULAR, size))


def make_plate(pictures, contacts):
    canvas = Image.new("RGB", (1580, 910), PAPER)
    draw = ImageDraw.Draw(canvas)
    text(draw, (22,13), "固定した水面目線から、着く足を追う", 38, bold=True)
    text(draw, (24,67), "同じ範囲を拡大。右足は朱色、左足は白。円は靴の投影位置。草・水による遮蔽は各コマ共通。", 24)
    panels = [
        (1,"01　右足を浅底に置く", "右のみ接地。靴の下に砂底がある。"),
        (7,"07　右足が水際を越える", "左はまだ水中。左右の高さが違う。"),
        (8,"08　左足が岸へ続く", "赤白標と草の奥で、両足が水面上。"),
    ]
    crop = (250,115,620,325)
    crop_width = 490
    scale = crop_width / (crop[2]-crop[0])
    for i, (n,title,caption) in enumerate(panels):
        x = 22 + i*521
        text(draw, (x,126), title, 29, bold=True)
        image = pictures[n].crop(crop).resize((crop_width,278),Image.Resampling.NEAREST)
        canvas.paste(image, (x,176))
        for station in ([n] if n==1 else [n-1,n]):
            row = contacts[station-1]
            u,v = project((float(row["x_m"]),float(row["centre_y_m"])+.045,float(row["z_m"])))
            cx=x+(u-crop[0])*scale; cy=176+(v-crop[1])*scale
            # An open leader, outside the shoe, lets vegetation remain visible.
            side=1 if station==n else -1
            color="#ffe3b6" if station%2 else "#eaf7f4"
            radius=10
            draw.ellipse((cx-radius,cy-radius,cx+radius,cy+radius),outline="#20362f",width=5)
            draw.ellipse((cx-radius+1,cy-radius+1,cx+radius-1,cy+radius-1),outline=color,width=2)
            end=(cx+side*55,cy-45 if side>0 else cy+32)
            line=[(cx+side*9,cy+(-5 if side>0 else 5)),end]
            draw.line(line,fill="#21382f",width=7);draw.line(line,fill=color,width=3)
            draw.rounded_rectangle((end[0]-16,end[1]-17,end[0]+16,end[1]+17),5,fill="#234036")
            text(draw, end,str(station),22,"white",True,"mm")
        text(draw,(x,466),caption,23)
    draw.line((22,526,1558,526),fill="#9bad9f",width=2)
    text(draw,(22,545),"足を置く順　／　水面から足裏中央まで",32,bold=True)
    text(draw,(22,593),"高さは元の地形三角形を照会。次の足が接地してから後ろの足を上げる設計例。",24)
    y0=735
    draw.line((34,y0,1540,y0), fill=TEAL, width=3)
    text(draw,(33,703),"水面 0 m",19,TEAL)
    for i,row in enumerate(contacts):
        x=230+i*176
        h=float(row["centre_y_m"]); sy=round(y0-305*h)
        wet=h<0
        if wet:draw.rectangle((x-53,y0+2,x+53,sy),fill="#c5e0dd")
        else:draw.rectangle((x-53,sy,x+53,y0-2),fill="#dac5a1")
        draw.line((x-54,sy,x+54,sy),fill=INK,width=4)
        text(draw,(x,681),f'{i+1}  {"右" if i%2==0 else "左"}',27, OCHRE if i%2==0 else INK,True,"mm")
        text(draw,(x,856),f"{h:+.3f}",24,INK,True,"mm")
    text(draw,(32,856),"接地高 (m)",22,INK,False,"lm")
    canvas.save(HERE/"steps.jpg",quality=93,subsampling=0,optimize=True)


def main():
    with TemporaryDirectory() as temp:
        work=Path(temp)
        with ZipFile(SOURCE) as archive:
            for name in archive.namelist():
                entry=Path(name)
                if entry.parent==Path("natural-environment") and (entry.suffix in {".h",".hpp"} or entry.name in {"nature.cpp","build_plates.py"}):
                    (work/entry.name).write_bytes(archive.read(name))
        subprocess.run(["patch","--batch","-p0","-i",str(HERE/"inlet.patch")],cwd=work,check=True)
        app=work/"sample"
        subprocess.run(["g++","-O2","-std=c++17","-fopenmp","-I",str(work),str(HERE/"step-view.cpp"),"-o",str(app)],check=True)
        subprocess.run([str(app),"measure",str(HERE/"footsteps.csv")],check=True)
        with (HERE/"footsteps.csv").open() as f:
            rows=list(csv.DictReader(f))
        spec=importlib.util.spec_from_file_location("inlet_plates",work/"build_plates.py")
        source=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(source)
        pictures={}
        for n in (1,7,8):
            prefix=work/f"step-{n}"
            subprocess.run([str(app),str(n),str(prefix)],env={**os.environ,"OMP_NUM_THREADS":os.getenv("OMP_NUM_THREADS","2")},check=True)
            pictures[n]=source.particles(prefix,"inlet","clearbed")
        make_plate(pictures, rows)


if __name__ == "__main__":
    main()
