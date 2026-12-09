"""Draw D03's three age classes from D01 native models, including both p37 crowns."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "d01"))
from tree_angles import load_saved_renderer, TREES

def main():
    W, H = 450, 465
    panels = [
        ("実生", "R049-038", TREES / "R049-038.bbmodel"),
        ("若マツ・元の葉量", "T043-010", TREES / "T043-010.bbmodel"),
        ("若マツ・37頁の間引き案", "T043-010", HERE.parent / "d01/T043-010-crown.bbmodel"),
        ("成木", "T076-121", TREES / "T076-121.bbmodel"),
    ]
    canvas = Image.new("RGB",(4*W, H+92), "#ecede4")
    draw = ImageDraw.Draw(canvas)
    face = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    with TemporaryDirectory() as td:
        folder = Path(td)
        render = load_saved_renderer(folder)
        render.OUT = folder
        aim = np.array([0.,4.65,0.])
        eye = aim + render.norm(np.array([-.24,.035,-1.]))*65.
        cam = render.makecam(eye, aim, 45, W, H)
        cam[13] = 36.0
        for i,(label,tree,source) in enumerate(panels):
            # readmodel uses the filename as a key; the comparative pair has one specimen ID.
            (folder/(tree+".bbmodel")).write_bytes(source.read_bytes())
            render.readmodel.cache_clear()
            geo, atlas, _, _ = render.readmodel(tree)
            im = np.zeros((H,W,3),np.uint8); im[:] = (231,233,223)
            depth = np.zeros((H,W),np.float32)
            material = np.full((H,W),-1,np.int16)
            render.lib(geo.ctypes.data,geo.size//15,atlas.ctypes.data,W,H,cam.ctypes.data,
                       depth.ctypes.data,material.ctypes.data,im.ctypes.data)
            canvas.paste(Image.fromarray(im),(i*W,92))
            draw.text((i*W+18,6),label,font=ImageFont.truetype(face,29),fill="#1a3d35")
            draw.text((i*W+18,49),tree,font=ImageFont.truetype(face,22),fill="#53645a")
            zero=round(H/2+aim[1]*cam[13])+92
            for m in range(11):
                y=zero-36*m
                draw.line((i*W+8,y,i*W+(26 if m%2==0 else 18),y),fill="#789185",width=2)
            draw.line((i*W,88,i*W+W-8,88),fill="#829b8a",width=2)
    canvas.save(HERE/"age.jpg",quality=92,subsampling=0,optimize=True)

if __name__ == "__main__":
    main()
