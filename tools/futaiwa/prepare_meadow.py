"""Rebuild portable C plants and the local R root, verifying the adopted byte streams."""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DESIGN = ROOT / "docs/progress/09.1-02/futaiwa"
TERRAIN = ROOT / "docs/progress/09.1-01/futaiwa/terrain"
RGBA_SHA = "c7c347cb15c214540caecb422c68d80312835c06a4e5efb1ea4ba092ab64550d"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_hash(data, expected, label):
    actual = hashlib.sha256(data).hexdigest()
    if actual != expected:
        raise ValueError(f"{label}: expected {expected}, got {actual}")
    return actual


def run(out):
    plants = DESIGN / "meadow/plants"
    foot = DESIGN / "foot"
    review = read_json(foot / "photos/R/camera.json")
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as directory:
        kit = Path(directory) / "plants"
        shutil.copytree(plants, kit)
        with np.load(kit / "source-inputs-delta.npz", allow_pickle=False) as delta:
            inputs = dict(delta)
        for index, name, key in [(2, "basin.npz", "terrain"), (3, "route.csv", "route")]:
            data = (TERRAIN / name).read_bytes()
            if name == "route.csv":
                data = data.replace(b"\r\n", b"\n")
            inputs[f"hash{index}"] = check_hash(data, review["geo"][key], name)
            inputs[f"f{index}"] = np.frombuffer(data, dtype=np.uint8)
        np.savez(kit / "source-inputs.npz", **inputs)
        subprocess.run([sys.executable, str(kit / "rebuild8.py"), "--out", str(out)], check=True)

        root_kit = Path(directory) / "foot"
        shutil.copytree(foot, root_kit)
        shutil.copyfile(TERRAIN / "basin.npz", root_kit / "inputs/basin.npz")
        subprocess.run([sys.executable, str(root_kit / "replay/foot.py"), "--out", str(out / "root")], check=True)

    for key in ("grass", "flowers"):
        mesh = np.load(out / f"{key}.npy", mmap_mode="r")
        check_hash(mesh, review["geo"]["sha256"][key], key)
    sys.path.insert(0, str(plants))
    from plants8 import apply_atlas
    layers = apply_atlas(np.empty((0, 64, 64, 4), dtype=np.uint8))[205:216]
    check_hash(layers, RGBA_SHA, "205-215 RGBA")
    np.save(out / "plant-rgba.npy", layers)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    run(parser.parse_args().out.resolve())
