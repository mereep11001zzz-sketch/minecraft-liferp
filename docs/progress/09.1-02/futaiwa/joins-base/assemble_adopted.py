"""Assemble the adopted R meshes from verified GitHub inputs. See README.md."""
from pathlib import Path
from tempfile import TemporaryFile
import hashlib
import json
import sys
import numpy as np

forest, baseline, plants, target = map(Path, sys.argv[1:])
target.mkdir(parents=True, exist_ok=False)
foot = Path(__file__).resolve().parent.parent / "foot"
audit = json.loads((Path(__file__).resolve().parent / "joins/generated/audit.json").read_text())
review = json.loads((foot / "photos/R/camera.json").read_text())
interval = json.loads((foot / "wood/model/interval.json").read_text())

def file_sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def check(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label}: {actual} != {expected}")

def save_accepted(key, mesh):
    digest = hashlib.sha256(memoryview(np.ascontiguousarray(mesh)).cast("B")).hexdigest()
    check(digest, review["geo"]["sha256"][key], key)
    np.save(target / f"{key}.npy", mesh)

sources = {
    "wood": forest / "wood/generated/wood.npy",
    "leaves": forest / "wood/generated/leaves.npy",
    "herbs": baseline / "run/work/form4/ground/herbs.npy",
    "floor": forest / "floor/generated/extra.npy",
}
for key, source in sources.items():
    parent_sha = audit["input_sha256"][key]
    check(file_sha(source), parent_sha, f"{key} F7")
    mesh = np.load(source, allow_pickle=False)
    if key == "floor":
        keep = ~np.isin(mesh[:, 8], [185, 186, 187])
        check(int((~keep).sum()), review["geo"]["removed_F7_slope_grass_vertices"], key)
        save_accepted(key, mesh[keep])
        continue
    with np.load((Path(__file__).resolve().parent / "joins/delta") / f"{key}.npz", allow_pickle=False) as delta:
        check(str(delta["parent"]), parent_sha, key)
        mesh[delta["row"], :6] = delta["values"]
        result_sha = str(delta["result"])
    check(result_sha, audit["outputs"][key]["sha256"], key)
    # 監査表のJハッシュはNPYヘッダーを含む。
    with TemporaryFile() as staged:
        np.save(staged, mesh, allow_pickle=False)
        staged.seek(0)
        check(hashlib.file_digest(staged, "sha256").hexdigest(), result_sha, f"{key} J")
    if key == "wood":
        lo, hi = interval["replace_rows"]
        replacement = foot / "wood/model/foot.npy"
        check(file_sha(replacement), review["source_sha256"]["corrected_foot"], "T076-121")
        mesh = np.concatenate((mesh[:lo], np.load(replacement, allow_pickle=False), mesh[hi:]))
    save_accepted(key, mesh)

save_accepted("shrubs", np.load(baseline / "run/work/form4/ground/shrubs.npy", allow_pickle=False))
for key, file_name in [("grass", "grass.npy"), ("flowers", "flowers.npy")]:
    check(file_sha(plants / file_name), review["source_sha256"][f"approved_{key}"], key)
    save_accepted(key, np.load(plants / file_name, allow_pickle=False))
