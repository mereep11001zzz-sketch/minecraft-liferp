"""正面から同一縮尺で果枝4状態を投影する。入力は編集済みのFree Model。"""
import base64
import io
import json
import math
from pathlib import Path

from PIL import Image

folder = Path(__file__).resolve().parent
model = json.loads((folder / "orchard-branch.bbmodel").read_text())
elements = {cube["uuid"]: cube for cube in model["elements"]}
texture = Image.open(io.BytesIO(base64.b64decode(model["textures"][0]["source"].split(",")[1])))
titles = ["実寸寄りの花", "読取り用の花", "幼果", "採取跡"]
scale = 28
pieces = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="150" viewBox="0 0 1000 150">',
          '<rect width="1000" height="150" fill="#f6f7f1"/>']
for number, node in enumerate(model["outliner"]):
    group = next(g for g in model["groups"] if g["uuid"] == node["uuid"])
    origin_x = group["origin"][0]
    left = 25 + number * 247
    cubes = [elements[key] for key in node["children"]]
    for cube in sorted(cubes, key=lambda c: -c["from"][2]):
        x, y = cube["from"][:2]
        X, Y = cube["to"][:2]
        px, py = cube["origin"][:2]
        assert cube["rotation"][:2] == [0, 0], cube["name"]
        angle = math.radians(cube["rotation"][2])
        uv = cube["faces"]["north"]["uv"]
        color = "#%02x%02x%02x" % texture.getpixel((int(uv[0]), int(uv[1])))
        points = []
        for mx, my in [(x,y), (X,y), (X,Y), (x,Y)]:
            dx, dy = mx-px, my-py
            vx = px + dx*math.cos(angle) - dy*math.sin(angle)
            vy = py + dx*math.sin(angle) + dy*math.cos(angle)
            points.append(f"{left+(vx-origin_x)*scale:.2f},{91-vy*scale:.2f}")
        pieces.append(f'<polygon points="{" ".join(points)}" fill="{color}"/>')
    pieces.append(f'<text x="{left}" y="129" font-family="Noto Sans CJK JP,sans-serif" font-size="20" fill="#29483a">{titles[number]}</text>')
pieces.append("</svg>")
(folder / "branch-front.svg").write_text("\n".join(pieces) + "\n")
