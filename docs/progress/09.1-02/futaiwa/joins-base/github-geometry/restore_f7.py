"""Recover the approved F7 geometry parents using this GitHub checkout only."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
from zipfile import ZipFile

PARTS = range(18)
ARCHIVE_SHA256 = "55a8e2245363ded5ca219d6b047e7a58c4c56edee97c581c55576b5ec56a62b1"
MEMBERS = {
    "F7_SCENE/wood/generated/wood.npy": "29893eac0e76f9017c33e8deedf5092070bfbd2b5f94056c8aa9c2f91a405822",
    "F7_SCENE/wood/generated/leaves.npy": "e47f3568c87b7af0bb1e3c72c2b27aaf3fb239cdb32fa33506a21f948a63f6b7",
    "F7_SCENE/floor/generated/extra.npy": "ee1c16d52f8ad38de3934547e93e1820e1ecb3ac74647bdec80cf90f67d865cc",
    "BASE_RUN/run/work/form4/ground/herbs.npy": "c64329a973106914408c838e962cbb5612c195783e2fdd65f39e06ec0e36ce37",
    "BASE_RUN/run/work/form4/ground/shrubs.npy": "c7ee4b8112ba8265ccb75ccf6767808394d296b227a26d0e9011c278bfa5d855",
}

def check(actual, expected, name):
    if actual != expected:
        raise ValueError(f"{name}: SHA-256 {actual} does not match {expected}")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="A directory that does not yet exist.")
    args = parser.parse_args()
    out = args.out.resolve()
    if out.exists():
        parser.error("--out must not exist; existing files will not be overwritten")
    source = Path(__file__).resolve().parent
    recovery = {}
    with tempfile.TemporaryDirectory() as tmp:
        bundle = Path(tmp) / "geometry.zip"
        with bundle.open("wb") as stream:
            for i in PARTS:
                with (source / f"geometry.part-{i:02}").open("rb") as part:
                    shutil.copyfileobj(part, stream)
        with bundle.open("rb") as stream:
            check(hashlib.file_digest(stream, "sha256").hexdigest(), ARCHIVE_SHA256, "archive")
        with ZipFile(bundle) as archive:
            expected_names = set(MEMBERS) | {"manifest.json"}
            if len(archive.namelist()) != len(expected_names) or set(archive.namelist()) != expected_names:
                raise ValueError("Archive has unexpected members")
            for name, expected in MEMBERS.items():
                with archive.open(name) as src:
                    digest = hashlib.file_digest(src, "sha256").hexdigest()
                check(digest, expected, name)
                recovery[name] = digest
            out.mkdir(parents=True, exist_ok=False)
            for name in MEMBERS:
                path = out / name
                path.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(name) as src, path.open("xb") as dest:
                    shutil.copyfileobj(src, dest)
                with path.open("rb") as src:
                    check(hashlib.file_digest(src, "sha256").hexdigest(), MEMBERS[name], name)
    print(json.dumps({"verified": recovery, "output": str(out)}, indent=2))

if __name__ == "__main__":
    main()
