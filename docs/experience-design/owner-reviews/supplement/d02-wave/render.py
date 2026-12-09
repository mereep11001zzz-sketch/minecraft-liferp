"""Rebuild the D02 breaking-wave review with the saved sea and coast geometry."""
import json
import os
import subprocess
import hashlib
import tempfile
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from PIL import Image
import plates

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parents[2]
TIMES = {"arrival": 0., "shoal": 2.60, "strike": 3.45, "back": 5.60}
CONTROLS = {"no-air": 2, "no-foam": 1, "clear": 3}


def compile_plate(source, target):
    subprocess.run(["g++", "-std=c++17", "-O3", "-fopenmp", str(source), "-o", str(target)], check=True)


def prepare(archive, directory, filename, delta):
    with ZipFile(DESIGN / archive) as source:
        for info in source.infolist():
            name = Path(info.filename).name
            if name.endswith((".h", ".hpp")) or name == filename:
                (directory / name).write_bytes(source.read(info))
    subprocess.run(["patch", "--silent", "-p0", "-i", str(HERE / delta)], check=True, cwd=directory)
    binary = directory / "draw"
    compile_plate(directory / filename, binary)
    return binary


def waves(work, frames, environment):
    folder = work / "wave"
    folder.mkdir()
    draw = prepare("phase-02-wave-source.zip", folder, "sea.cpp", "wave.patch")
    schedule = work / "coast.txt"
    times = [f"{name} 1 {time} 0 0" for name, time in TIMES.items()]
    controls = [f"{name} 1 3.45 {switch} 0" for name, switch in CONTROLS.items()]
    schedule.write_text("\n".join(times + controls) + "\n")
    evidence = {"switch_pixels": {}, "sand_Z9": {}}
    for coast in ["sand", "rock"]:
        subprocess.run([draw, coast, "closer", "840", "465", str(frames / (coast+"-")), schedule],
                       check=True, env=environment)
        full = np.asarray(Image.open(frames / (coast + "-strike.ppm")))
        matches = {}
        for name in CONTROLS:
            switched = np.asarray(Image.open(frames / f"{coast}-{name}.ppm"))
            matches[name] = int(np.any(full != switched, axis=2).sum())
            assert matches[name] > 0
        evidence["switch_pixels"][coast] = matches
    subprocess.run([draw, "sand", "sections", "0", "0", str(frames / "section-"), schedule], check=True)
    for name, time in TIMES.items():
        section = np.genfromtxt(frames / f"section-{name}.csv", names=True, delimiter=",")
        wet = (section["y"] > section["ground"]+.004) & (section["x"] < 12)
        observation = {"film_front_m": float(section["x"][wet].min())}
        if name != "back":
            crest = section[abs(section["u"]-(15.2-2.5*time)) < 3]
            peak = crest[np.argmax(crest["y"])]
            observation.update({"crest_X_m": float(peak["x"]), "crest_Y_m": float(peak["y"])})
        evidence["sand_Z9"][name] = observation
    return evidence


def check_source(path, expected):
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != expected:
        raise ValueError(f"Unexpected source: {path}")


def legacy(work, frames, env, evidence):
    # The published original already contains no airborne spray.
    # Add its diagnostic overlay and a foam switch without changing the archived water pass.
    folder = work / "legacy"
    folder.mkdir()
    draw = prepare("phase-02-wave-source.zip", folder, "sea.cpp", "legacy-switches.patch")
    schedule = work / "legacy-frames.txt"
    schedule.write_text("strike 1 3.45 0 0\nno-air 1 3.45 2 0\nno-foam 1 3.45 1 0\nclear 1 3.45 3 0\n")
    reference = work / "legacy-native.txt"
    reference.write_text("native 1 3.45 2 0\n")
    with ZipFile(DESIGN / "phase-02-wave-source.zip") as source:
        manifest = {path: digest for digest, path in (line.split() for line in source.read("images-sha256.tsv").decode().splitlines())}
    for coast, ja in [("sand", "砂浜"), ("rock", "岩岸")]:
        prefix = str(frames / ("legacy-" + coast + "-"))
        subprocess.run([draw, coast, "closer", "1040", "576", prefix, reference], check=True, env=env)
        png = frames / ("legacy-" + coast + "-native.png")
        Image.open(prefix+"native.ppm").save(png, optimize=True)
        sha = hashlib.sha256(png.read_bytes()).hexdigest()
        if sha != manifest[f"plates/{coast}-closer-strike.png"]:
            raise ValueError(f"Historical reference mismatch: {coast}: {sha}")
        subprocess.run([draw, coast, "closer", "840", "465", prefix, schedule], check=True, env=env)
        conditions = [("水面泡あり　／　診断飛沫あり", "strike"), ("水面泡あり　／　飛沫なし（旧条件）", "no-air"),
                      ("水面泡なし　／　診断飛沫あり", "no-foam"), ("水面泡なし　／　飛沫なし", "clear")]
        views = [(label, plates.crest_crop(Image.open(prefix + flag + ".ppm"))) for label, flag in conditions]
        plates.panel_grid(views, f"{ja}　旧波面 3.45 秒。旧図は右上の条件。飛沫を重ねた左列と、泡を外した下段でも右下の帯を追う。", HERE / f"legacy-{coast}.jpg")
        cols = [np.asarray(crop) for _, crop in views]
        evidence.setdefault("legacy_crest", {})[coast] = {
            "original_no_air_1040x576_png_sha256": sha,
            "rectangle_px_xyxy_exclusive": [292,172,840,464],
            "changed_from_both_on": {mode:int(np.any(cols[0] != arr,axis=2).sum()) for (_,mode),arr in zip(conditions[1:],cols[1:])},
        }


def main():
    check_source(DESIGN / "phase-02-wave-source.zip", "841b6c85ce8787061842f2de6f1ae2cf2e057429dc4a5f8796fdcb53adfd95bb")
    check_source(HERE.parents[1] / "figures/d02-wave-2.jpg", "633da48662b56fe2069cc4c74c1497279e4fd265b312f9f0a06d0c6aaa3076f8")
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        frames = work / "frames"
        frames.mkdir()
        env = {**os.environ, "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS", "3")}
        evidence = waves(work, frames, env)
        legacy(work, frames, env, evidence)
        plates.build(frames, HERE, evidence)
        for coast, name in [("sand", "砂浜"), ("rock", "岩岸")]:
            controls = [("水面泡あり　／　飛沫あり", "strike"), ("水面泡あり　／　飛沫なし", "no-air"),
                        ("水面泡なし　／　飛沫あり", "no-foam"), ("水面泡なし　／　飛沫なし", "clear")]
            crops = [(label, plates.crest_crop(Image.open(frames / f"{coast}-{mode}.ppm"))) for label, mode in controls]
            plates.panel_grid(crops, f"{name}　通常波 3.45 秒。全コマ同じ範囲を拡大。波肩の白い泡と滴を外して、右下の水面を追う。", HERE / f"crest-{coast}.jpg")
            raw = [np.asarray(im) for _, im in crops]
            count = lambda a, b: int(np.any(a != b, axis=2).sum())
            evidence.setdefault("crest_crop", {})[coast] = {
                "rectangle_px_xyxy_exclusive": [292,172,840,464],
                "changed_from_both_on": {mode:count(raw[0], item) for (_, mode), item in zip(controls[1:],raw[1:])}
            }
        (HERE / "measurements.json").write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
