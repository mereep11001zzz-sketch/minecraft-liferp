"""Project the actual dimensions of the four Blockbench fixtures to editable SVG."""
import base64
import hashlib
import io
import json
from itertools import product
from pathlib import Path

import numpy as np
from PIL import Image

BOOKS = Path(__file__).resolve().parent.parent / "books"
MODELS = [
    ("D13", "boundary", "球と試験面・線の縁"),
    ("D16", "transfer", "鍋・お玉・受皿"),
    ("D17", "board", "同寸の二材と欠損検査帯"),
    ("D18", "opening", "開口・台車と余白"),
]
CUBE_FACES = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1),
              (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]


def average_material_color(texture):
    encoded = texture["source"].split(",", 1)[1]
    with Image.open(io.BytesIO(base64.b64decode(encoded))) as image:
        return np.asarray(image.convert("RGB")).mean(axis=(0, 1))


def material_polygons(element):
    if element["type"] == "mesh":
        for face in element["faces"].values():
            yield [element["vertices"][v] for v in face["vertices"]], face["texture"]
    elif element["type"] == "cube":
        corners = list(product(*zip(element["from"], element["to"])))
        for face_name, indices in zip(("west", "east", "down", "up", "north", "south"), CUBE_FACES):
            yield [corners[i] for i in indices], element["faces"][face_name]["texture"]
    else:
        raise ValueError(f"Unsupported element: {element['type']}")


def project(phase, stem, title):
    folder = BOOKS / phase
    source = (folder / f"{stem}.bbmodel").read_bytes()
    model = json.loads(source)
    colors = [average_material_color(tex) for tex in model["textures"]]
    direction = np.array([0.34, 0.94, 1.3])
    direction /= np.linalg.norm(direction)
    right = np.cross([0, 1, 0], direction)
    right /= np.linalg.norm(right)
    up = np.cross(direction, right)
    surfaces = []
    for part, element in enumerate(model["elements"]):
        if any(element.get("rotation", [])):
            raise ValueError("These unrotated fixtures use model-space coordinates.")
        for coordinates, texture in material_polygons(element):
            vertices = np.asarray(coordinates)
            normal = np.cross(vertices[1] - vertices[0], vertices[-1] - vertices[0])
            normal /= max(np.linalg.norm(normal), 1e-9)
            shade = 0.72 + 0.28 * abs(np.dot(normal, [0.16, 0.91, 0.38]))
            rgb = np.clip(colors[texture] * shade, 0, 255).astype(int)
            tint = "#" + "".join(f"{component:02x}" for component in rgb)
            screen = np.stack((vertices @ right, -vertices @ up), axis=1)
            # In the top-marked fixtures, draw each layer on its substrate.
            # Sorting whole, nearly coplanar polygons by centre hides narrow markings.
            layer = part if phase in ("D13", "D17") else 0
            surfaces.append(((layer, np.mean(vertices @ direction)), screen, tint))

    points = np.concatenate([xy for _, xy, _ in surfaces])
    lower, upper = points.min(axis=0), points.max(axis=0)
    scale = min(np.array([690, 220]) / (upper - lower))
    centre = (upper + lower) / 2
    polygons = []
    for _, screen, color in sorted(surfaces, key=lambda item: item[0]):
        pixels = (screen - centre) * scale + [380, 136]
        coords = " ".join(f"{x:.1f},{y:.1f}" for x, y in pixels)
        polygons.append(f'<polygon points="{coords}" stroke="{color}" stroke-width="0.45" fill="{color}"/>')
    digest = hashlib.sha256(source).hexdigest()
    (folder / "model-view.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="760" height="280" viewBox="0 0 760 280">'
        f'<title>{title}</title><desc>Source {stem}.bbmodel SHA-256 {digest}. Orthographic study.</desc>'
        '<rect width="760" height="280" fill="#f7f6ef"/>' + "".join(polygons) + "</svg>\n"
    )


if __name__ == "__main__":
    for phase, stem, title in MODELS:
        project(phase, stem, title)
