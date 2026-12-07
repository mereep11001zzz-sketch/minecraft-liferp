"""Read back the packaged GPU streams, plant records and RGBA texels."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from PIL import Image

from prepare_meadow import DESIGN, RGBA_SHA, check_hash, read_json
from vegetation import KINDS


def verify(jar):
    geo = read_json(DESIGN / "foot/photos/R/camera.json")["geo"]
    expected_owners = read_json(DESIGN / "meadow/plants/generated/reproduction-check.json")["full_file_sha256"]
    base = "assets/liferp/basin/"
    report = {}
    with ZipFile(jar) as archive:
        for key in ("retained", *KINDS):
            name = "land" if key == "retained" else key
            sha = hashlib.sha256()
            count = 0
            with archive.open(base + name + ".mesh") as stream:
                while data := stream.read(80 * 65536):
                    gpu = np.frombuffer(data, dtype="<f4").reshape(-1, 20)
                    original = gpu[:, :15].copy()
                    if key == "retained":
                        original[:, 3:8] = gpu[:, 15:20]
                    elif not np.array_equal(gpu[:, 3:8], gpu[:, 15:20]):
                        raise ValueError(f"{key}: physical normal or UV differs in the GPU stream")
                    sha.update(original)
                    count += len(gpu)
            lo, hi = geo["ranges"][key]
            if sha.hexdigest() != geo["sha256"][key] or count != hi - lo:
                raise ValueError(f"{key}: {count} vertices, SHA-256 {sha.hexdigest()}")
            report[key] = {"vertices": count, "sha256": sha.hexdigest()}
        packed = np.array(Image.open(io.BytesIO(archive.read("assets/liferp/textures/basin.png"))))
        atlas = packed.reshape(18, 64, 12, 64, 4).transpose(0, 2, 1, 3, 4).reshape(216, 64, 64, 4)
        materials = read_json(DESIGN / "materials/expected.json")
        report["atlas_rgba"] = check_hash(atlas, materials["atlas_rgba_sha256"], "complete atlas")
        report["materials_205_215"] = check_hash(atlas[205:216], RGBA_SHA, "C pigments")
        woody = atlas[[8, 9, 10, 11, 12, 13, 23, 24, 25], :, :, 3].copy()
        report["woody_cutout_alpha"] = check_hash(woody, materials["woody_cutout_alpha"], "cutout alpha")
        report["material_ids"] = {key: check_hash(atlas[int(key)], value, key)
                                  for key, value in materials["rgba_sha256_by_used_material"].items()}
        for key in ("grass-owners.npy", "flowers-owners.npy"):
            report[key] = check_hash(archive.read(base + "vegetation/" + key), expected_owners[key], key)
        with np.load(io.BytesIO(archive.read(base + "vegetation/plants.npz")), allow_pickle=False) as plants:
            report["plant_arrays"] = {k: check_hash(plants[k], v, k) for k, v in
                                      read_json(Path(__file__).with_name("plant-arrays.json")).items()}
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jar", type=Path)
    print(json.dumps(verify(parser.parse_args().jar), indent=2))
