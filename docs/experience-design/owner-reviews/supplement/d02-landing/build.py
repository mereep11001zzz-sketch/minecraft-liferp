"""Rebuild review figures from the saved inlet renderer. No game files are touched."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import zipfile
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / "phase-02-nature-source.zip"
FONT = os.environ.get("REVIEW_FONT", "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")
W, H = 740, 415
INK, MUTED = "#183b37", "#405f5b"

def font(size):
    return ImageFont.truetype(FONT, size)

def plate(panels, filename):
    gutter, margin, caption_h = 16, 12, 82
    sheet = Image.new("RGB", (W * 2 + gutter + margin * 2, (H + caption_h) * 2 + gutter + margin * 2), "#f6f6ee")
    draw = ImageDraw.Draw(sheet)
    for i, (image, heading, caption) in enumerate(panels):
        x = margin + (i % 2) * (W + gutter)
        y = margin + (i // 2) * (H + caption_h + gutter)
        draw.text((x + 2, y), heading, fill=INK, font=font(28))
        draw.text((x + 2, y + 42), caption, fill=MUTED, font=font(22))
        sheet.paste(image, (x, y + caption_h))
    sheet.save(HERE / filename, quality=94, subsampling=0, optimize=True)

def main():
    with tempfile.TemporaryDirectory() as temporary:
        directory = Path(temporary)
        with zipfile.ZipFile(SOURCE) as archive:
            for name in archive.namelist():
                member = Path(name)
                if member.parent == Path("natural-environment") and (
                    member.name in {"nature.cpp", "build_plates.py"} or member.suffix in {".h", ".hpp"}
                ):
                    destination = directory / member
                    destination.parent.mkdir(exist_ok=True)
                    destination.write_bytes(archive.read(name))
        src = directory / "natural-environment"
        subprocess.run(["patch", "--batch", "-p0", "-i", str(HERE / "inlet.patch")], cwd=src, check=True)
        app = src / "inlet"
        subprocess.run(["g++", "-O3", "-std=c++17", "-fopenmp", str(src / "nature.cpp"), "-o", str(app)], check=True)
        sys.path.insert(0, str(src))
        from build_plates import particles
        def take(mode, camera):
            prefix = src / (mode + "-" + camera)
            subprocess.run([str(app), "inlet", mode, camera, str(prefix)], check=True,
                           env={**os.environ, "OMP_NUM_THREADS":os.environ.get("OMP_NUM_THREADS", "2")})
            return particles(prefix, "inlet", mode)
        rows = [
            (take("clearbed", "route0"), "1　水面から出口を探す", "赤白標の先。張り出した岩と低い砂縁が見える。"),
            (take("clearbed", "route1"), "2　高い縁を避けて回る", "同じ岩の横を通り、低い浜へ向きを合わせる。"),
            (take("clearbed", "route2"), "3　浅底に足を置く", "足元の水深約0.27 m。底から続く砂を追う。"),
            (take("clearbed", "route3"), "4　低い砂の縁から上がる", "上がった砂は水面＋0.125 m。岸際で横を向く。"),
        ]
        plate(rows, "return-route.jpg")
if __name__ == "__main__":
    main()
