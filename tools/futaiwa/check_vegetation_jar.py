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
            # R4 extracts the bark rows of seven individuals into alternative buffers.
            # Restore the exact R order for the original-scene regression.
            split = key == "wood" and base + "wood-original.indices" in archive.namelist()
            if split:
                lo, hi = geo["ranges"][key]
                idx = np.frombuffer(archive.read(base + "wood-original.indices"), dtype="<i4")
                assert np.all((idx >= 0) & (idx < hi-lo)) and len(np.unique(idx)) == len(idx)
                joint = np.frombuffer(archive.read(base + "wood-original.mesh"), dtype="<f4").reshape(-1,20)
                assert np.array_equal(joint[:,3:8], joint[:,15:20])
                restored = np.empty((hi-lo,15), dtype="<f4")
                restored[idx] = joint[:,:15]
                shared = np.ones(hi-lo, dtype=bool)
                shared[idx] = False
                shared = np.flatnonzero(shared)
            with archive.open(base + name + ".mesh") as stream:
                while data := stream.read(80 * 65536):
                    gpu = np.frombuffer(data, dtype="<f4").reshape(-1, 20)
                    original = gpu[:, :15].copy()
                    if key == "retained":
                        original[:, 3:8] = gpu[:, 15:20]
                    elif not np.array_equal(gpu[:, 3:8], gpu[:, 15:20]):
                        raise ValueError(f"{key}: physical normal or UV differs in the GPU stream")
                    if split:
                        restored[shared[count:count+len(gpu)]] = original
                    else:
                        sha.update(original)
                    count += len(gpu)
            if split:
                assert len(shared) == count
                count += len(idx)
                sha.update(restored)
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
