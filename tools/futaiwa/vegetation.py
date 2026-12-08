"""Build Minecraft vertex streams from the verified R scene without changing its 15 fields."""
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from prepare_meadow import DESIGN, RGBA_SHA, check_hash, read_json
from review_geometry import write_review

KINDS = ("wood", "herbs", "shrubs", "leaves", "floor", "grass", "flowers")


def retained_indices(vertices, expected):
    triangles = vertices.reshape(-1, 3, 15)
    centers = triangles[:, :, :3].mean(axis=1)
    # The archived background generator reserves a two-metre margin around the basin.
    x, z = centers[:, 0], centers[:, 2]
    keep = (triangles[:, 0, 8] < 8) | (x < -2) | (x > 114) | (z < -2) | (z > 130)
    rows = np.repeat(keep, 3)
    check_hash(vertices[rows], expected, "retained terrain and distant trees")
    return rows


def write_mesh(source, target):
    vertices = np.load(source, mmap_mode="r")
    # The final five fields carry the physical normals and UVs for the existing shader.
    with target.open("wb") as stream:
        for start in range(0, len(vertices), 65536):
            part = vertices[start:start + 65536]
            np.column_stack((part, part[:, 3:8])).astype("<f4", copy=False).tofile(stream)


def write_vegetation(out, meadow_path, python):
    joins = DESIGN / "joins-base"
    metadata = out / "vegetation"
    metadata.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=out.parents[3]) as tmp:
        staging = Path(tmp)
        forest = staging / "parents"
        scene = staging / "scene"
        subprocess.run([sys.executable, str(joins / "github-geometry/restore_f7.py"),
                        "--out", str(forest)], check=True)
        meadow = meadow_path or staging / "meadow"
        if meadow_path is None:
            subprocess.run([python, str(Path(__file__).with_name("prepare_meadow.py")),
                            "--out", str(meadow)], check=True)
        subprocess.run([sys.executable, str(joins / "assemble_adopted.py"),
                        str(forest / "F7_SCENE"), str(forest / "BASE_RUN"), str(meadow), str(scene)], check=True)
        for key in KINDS:
            if key != "wood":
                write_mesh(scene / f"{key}.npy", out / f"{key}.mesh")
        write_review(out, scene, meadow / "plants.npz")
        owners = read_json(DESIGN / "meadow/plants/generated/reproduction-check.json")["full_file_sha256"]
        for key in ("grass-owners.npy", "flowers-owners.npy"):
            data = (meadow / key).read_bytes()
            check_hash(data, owners[key], key)
            (metadata / key).write_bytes(data)
        # This archive contains the six original arrays, including developmental stages and parent IDs.
        with np.load(meadow / "plants.npz", allow_pickle=False) as plants:
            expected = read_json(Path(__file__).with_name("plant-arrays.json"))
            for name, value in expected.items():
                check_hash(plants[name], value, name)
        shutil.copyfile(meadow / "plants.npz", metadata / "plants.npz")
        layers = np.load(meadow / "plant-rgba.npy", allow_pickle=False)
        check_hash(layers, RGBA_SHA, "205-215 RGBA")
        materials = staging / "materials"
        subprocess.run([python, str(DESIGN / "materials/prepare_forest_materials.py"),
                        "--c-atlas", str(meadow / "plant-rgba.npy"), "--out", str(materials)], check=True)
        atlas = np.load(materials / "atlas.npy", allow_pickle=False)
        vertex, land, depth = ((materials / name).read_text(encoding="utf-8")
                               for name in ("forest.vert", "forest.frag", "forest.depth.glsl"))
        return atlas, vertex, land, depth
