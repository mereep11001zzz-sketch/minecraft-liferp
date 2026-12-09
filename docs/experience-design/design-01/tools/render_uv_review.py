"""Paired UV review and publication refresh from the preserved r1/r2 BBMODEL bytes.

This is an offline exact-source design renderer, not Blockbench or Minecraft.
No geometry generation, material editing, plant relocation, water redesign, or
per-side camera adjustment occurs. The historical geometry comparisons remain
historical; every image labelled as the current terrain candidate uses r2.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil

import numpy as np
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.font_manager import FontProperties, fontManager

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
REPO = OUT.parents[2]
WORK = Path(os.environ.get("P01_WORK", str(REPO / "build/design01-work")))
WORK.mkdir(parents=True, exist_ok=True)
FIGURES = OUT / "figures"
FIGURES.mkdir(exist_ok=True)
RENDERER = REPO / "docs/experience-design/owner-reviews/supplement/d01-blockbench/render-review.py"
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
fontManager.addfont(FONT)
FP = FontProperties(fname=FONT)
plt.rcParams.update({"font.family": FP.get_name(), "axes.unicode_minus": False, "font.size": 13})
SITES = ("futaiwa", "estuary", "coast", "volcano")
NAMES = {"futaiwa": "双岩沢", "estuary": "河口", "coast": "砂浜・岩礁", "volcano": "火山の固定地盤"}
ZCUT = {"futaiwa": 59.5, "estuary": 84.5, "coast": 55.5, "volcano": 82.5}
BG, INK = "#f4f5f1", "#203641"
VERSION = "P01-R2-20261210"


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def save(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2,
        default=lambda x: x.tolist() if hasattr(x, "tolist") else str(x)) + "\n")


def geometry_hash(doc):
    data = copy.deepcopy(doc)
    for e in data["elements"]:
        for f in e.get("faces", {}).values():
            f.pop("uv", None)
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def clean_plant_inputs(raw):
    result = {k: v for k, v in raw.items() if not k.startswith("accepted-C/")}
    for rel in ["docs/progress/09.1-01/futaiwa/terrain/basin.npz",
                "docs/progress/09.1-01/futaiwa/terrain/route.csv",
                "docs/progress/09.1-02/futaiwa/meadow/plants/source-inputs-delta.npz",
                "docs/progress/09.1-02/futaiwa/meadow/plants/rebuild8.py",
                "docs/progress/09.1-02/futaiwa/meadow/plants/plants8.py"]:
        p = REPO / rel
        if p.is_file():
            result[rel] = sha(p)
    return result


def make_scene(rr, site):
    r = rr.Review()
    arrays, sources = {}, {}
    for rev in ("r1", "r2"):
        r.inputs = {}
        arrays[rev] = r.model(OUT / "models" / f"{site}-{rev}.bbmodel")
        sources[rev] = dict(r.inputs)
    documents = [json.loads((OUT / "models" / f"{site}-{v}.bbmodel").read_text()) for v in ("r1", "r2")]
    if geometry_hash(documents[0]) != geometry_hash(documents[1]):
        raise ValueError("Non-UV source changes detected: " + site)
    if not np.array_equal(arrays["r1"][:, :, :6], arrays["r2"][:, :, :6]):
        raise ValueError("Position or face-normal change detected: " + site)
    r.inputs = {}
    water = r.water(site)
    extras = [water]
    extra_inputs, extra_cache = {}, {}
    roots = np.empty((0, 3, 15), "f4")
    plants = roots
    j_inputs = {}
    if site == "futaiwa":
        extra_inputs["docs/progress/09.1-01/futaiwa/terrain/basin.npz"] = sha(REPO / "docs/progress/09.1-01/futaiwa/terrain/basin.npz")
        plants = r.inherited_plants()
        extra_cache = {k: v for k, v in r.inputs.items() if k.startswith("accepted-C/")}
        extra_inputs.update(clean_plant_inputs(r.inputs))
        r.inputs = {}
        jp = REPO / "docs/experience-design/review-sources/tree-revision/T076-121.bbmodel"
        record = REPO / "docs/progress/09.1-02/futaiwa/foot/inputs/T076-121.json"
        origin = json.loads(record.read_text())["objects"]["T076-121"]["origin"]
        tree = r.model(jp, offset=origin)
        j_inputs = dict(r.inputs)
        j_inputs[str(record.relative_to(REPO))] = sha(record)
        extra_inputs.update(j_inputs)
        doc = json.loads(jp.read_text())
        roots = r.model(jp, offset=origin, exclude=tuple(e["name"] for e in doc["elements"] if e["name"] != "roots-trunk-060"))
        extras += [plants, tree]
    scenes = {rev: np.concatenate([a, *extras]) for rev, a in arrays.items()}
    return r, arrays, scenes, sources, extra_inputs, extra_cache, plants, roots, j_inputs


def snapshot(r, data, name, camera, sources, site, rev, cache=None, **extra):
    r.inputs = dict(sources)
    im, meta = r.shot(data, name, camera["eye"], camera["target"],
        fov=camera["fov"], width=camera.get("width", 1600), height=camera.get("height", 900), mode=camera.get("mode", "textured"))
    meta.update({"version": VERSION, "site": site, "source_revision": rev,
        "script_sha256": sha(__file__), "renderer_sha256": sha(RENDERER),
        "raster_sha256": sha(RENDERER.with_name("raster.cpp")),
        "adoption": "pending", "Minecraft": False, "Blockbench_UI_checked": False,
        "geometry_generation": False, "actual_scene_sources_only": True,
        "static_water_reference": "none" if site == "volcano" else
             ("unchanged saved basin water levels" if site == "futaiwa" else "same opaque Y=60m plane"),
        **extra})
    if cache:
        meta["accepted_C_cache_sha256"] = cache
        meta["accepted_C_geometry"] = "Copied exact adopted C arrays, no relocation/resizing/retexturing"
    save(FIGURES / (name + ".json"), meta)
    return im, meta


def uv_section(site, source_tools, report):
    paths = [OUT / "models" / f"{site}-{rev}.bbmodel" for rev in ("r1", "r2")]
    triangles = [source_tools.source_mesh(p)[0] for p in paths]
    if not np.array_equal(*triangles):
        raise ValueError("Section source triangles differ: " + site)
    zcut = ZCUT[site]
    seg = [source_tools.section_lines(t, zcut) for t in triangles]
    if not np.array_equal(*seg):
        raise ValueError("Section intersections differ: " + site)
    y = seg[0][:, :, 1]
    ymin, ymax = np.floor(y.min() - 1), np.ceil(y.max() + 1)
    fig = plt.figure(figsize=(16, 8.5), layout="constrained", facecolor=BG)
    grid = fig.add_gridspec(2, 1, height_ratios=[4, 1.2])
    ax = fig.add_subplot(grid[0])
    ax.add_collection(LineCollection(seg[0], colors="#c17c37", linewidths=4.0, label="修正前 r1"))
    ax.add_collection(LineCollection(seg[1], colors="#137e7a", linewidths=1.8, linestyles="dashed", label="UV修正後 r2"))
    ax.set_xlim(1, 111);ax.set_ylim(ymin, ymax);ax.set_aspect("equal")
    ax.grid(alpha=.18);ax.set_xlabel("X (m)");ax.set_ylabel("Y (m)")
    ax.set_title(f"{NAMES[site]} | 同じ断面 Z={zcut:.1f}m・縦横1mを同じ縮尺", fontproperties=FP, fontsize=19)
    ax.legend(prop=FP, loc="upper left", fontsize=14)
    note = fig.add_subplot(grid[1]);note.axis("off")
    note.text(.01, .80, f"位置・面の順序・断面交点は一致。頂点座標の最大差 0m / 断面 {len(seg[0])} 線分が重なる。", fontproperties=FP, fontsize=16, color=INK)
    note.text(.01, .44, "変更したのは保存原本のUV座標。穴・厚み・張出し・採用道・支持面を動かしていない。", fontproperties=FP, fontsize=14, color=INK)
    note.text(.01, .08, "保存BBMODELとの三角面交差による実断面。衝突・歩行・Minecraft実機を検証した図ではない。", fontproperties=FP, fontsize=13, color=INK)
    path = FIGURES / f"uv-{site}-section.png"
    fig.savefig(path, dpi=150, facecolor=BG);plt.close(fig)
    data = {"image": path.name, "image_sha256": sha(path), "site": site,
        "source_files": {str(p.relative_to(REPO)): sha(p) for p in paths},
        "plane_z_m": zcut, "aspect": "equal", "x_limits_m": [1, 111],
        "section_segments_per_side": len(seg[0]), "triangle_arrays_identical": True,
        "section_segments_identical": True, "maximum_vertex_displacement_m": 0,
        "not_a_schematic": True, "runtime_collision_or_walk_test": False,
        "script_sha256": sha(__file__)}
    save(path.with_suffix(".json"), data)
    report["sections"][site] = data


def alias(name, original, meta):
    for suffix in [".jpg"]:
        shutil.copyfile(FIGURES / (original + suffix), FIGURES / (name + suffix))
    out = dict(meta);out["image"] = name + ".jpg";out["same_saved_render_as"] = original + ".jpg"
    save(FIGURES / (name + ".json"), out)
    return out


def synchronize_existing_manifests(report, details):
    path = OUT / "render-manifest.json"
    if path.exists():
        previous = json.loads(path.read_text())
        images = {x["image"]: x for x in previous["images"]}
        images.update({k: v for k, v in report["images"].items() if not k.startswith("uv-")})
        previous["images"] = list(images.values())
        previous["version"] = VERSION
        previous["current_candidate"] = "models/*-r2.bbmodel; full candidate frame refreshed from exact sources"
        previous["uv_pair_manifest"] = "uv-render-manifest.json"
        save(path, previous)
    for site in ("estuary", "coast", "volcano"):
        item = details["sites"][site]
        new_path = OUT / "models" / f"{site}-r2.bbmodel"
        if not new_path.is_file():
            continue
        item["sources"]["new"]["path"] = str(new_path.relative_to(REPO))
        item["sources"]["new"]["sha256"] = sha(new_path)
        for i, old in enumerate(item["images"]):
            if old["image"] in report["images"]:
                item["images"][i] = report["images"][old["image"]]
    details["version"] = VERSION
    details["current_candidate"] = "UV repaired r2; saved historical comparison cameras retained unchanged"
    save(OUT / "site-detail-manifest.json", details)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["comparisons", "refresh", "all"], default="all")
    parser.add_argument("--sites", default=",".join(SITES))
    args = parser.parse_args()
    sites = args.sites.split(",")
    rr = module("uv_exact_raster", RENDERER)
    rr.SCRATCH = WORK;rr.OUT = FIGURES
    source_tools = module("uv_section_helpers", HERE / "render_site_details.py")
    scene = json.loads((OUT / "scene.json").read_text())
    details = json.loads((OUT / "site-detail-manifest.json").read_text())
    manifest = OUT / "uv-render-manifest.json"
    report = json.loads(manifest.read_text()) if manifest.exists() else {
        "version": VERSION, "scope": "UV before/after paired exact-source design renders and current-candidate refresh",
        "not_Minecraft_or_Blockbench_UI": True, "images": {}, "sections": {}, "pairs": {}}
    report["script_sha256"] = sha(__file__)
    for site in sites:
        r, terrain, full, inputs, extras, cache, plants, roots, j_inputs = make_scene(rr, site)
        cams = scene["cameras"]
        overview = cams["overview" if site == "futaiwa" else site]
        if site == "futaiwa":
            foot = cams["foot"]
        else:
            d = details["sites"][site]["camera"]
            foot = {"eye": d["eye_m"], "target": d["foot_target_m"], "fov": d["horizontal_fov_degrees"]}
        if args.mode in ("comparisons", "all"):
            comparison = {"same_geometry": True, "same_materials": True, "views": {}}
            for view, camera in [("overview", overview), ("foot", foot)]:
                metas = []
                for label, rev in [("before", "r1"), ("after", "r2")]:
                    name = f"uv-{site}-{view}-{label}"
                    im, meta = snapshot(r, full[rev], name, camera, {**inputs[rev], **extras}, site, rev, cache,
                        comparison_side=label, comparison_group=f"uv-{site}-{view}", camera_fixed_between_sides=True)
                    report["images"][meta["image"]] = meta;metas.append(meta)
                for key in ["eye_m", "target_m", "horizontal_fov_degrees", "dimensions_px", "light_direction", "ambient", "directional", "triangles"]:
                    if metas[0][key] != metas[1][key]:raise ValueError("Unmatched comparison: " + key)
                comparison["views"][view] = {"before": metas[0]["image"], "after": metas[1]["image"], "camera_light_scale_equal": True}
            report["pairs"][site] = comparison
            uv_section(site, source_tools, report)
            save(manifest, report)
        if args.mode in ("refresh", "all"):
            if site == "futaiwa":
                for view in ["overview", "eye", "foot", "rock", "bank", "J", "ledge-detail"]:
                    for mode in ["textured", "clay"]:
                        if view == "J":
                            ar = np.concatenate([terrain["r2"], roots] + ([plants] if mode == "textured" else []))
                            src = {**inputs["r2"], **j_inputs}
                            if mode == "textured": src.update({k: v for k, v in extras.items() if k not in j_inputs})
                        else:
                            ar = full["r2"] if mode == "textured" else terrain["r2"]
                            src = {**inputs["r2"], **(extras if mode == "textured" else {})}
                        name = f"futaiwa-{view}-new-{mode}"
                        im, meta = snapshot(r, ar, name, {**cams[view], "mode": mode}, src, site, "r2", cache if mode == "textured" else {},
                            publication_role="current candidate", historical_comparison_side="unchanged saved B plus local shelves",
                            static_water_reference="none" if view == "J" or mode == "clay" else "unchanged saved basin water levels")
                        report["images"][meta["image"]] = meta
                for view in ["fps-front-a", "fps-foot", "fps-front-b"]:
                    im, meta = snapshot(r, full["r2"], view, {**cams[view], "width": 1200}, {**inputs["r2"], **extras}, site, "r2", cache,
                        publication_role="current candidate performance-test setup illustration", measured_FPS=False)
                    report["images"][meta["image"]] = meta
            else:
                views = [(site, cams[site])]
                if site == "coast":views.append(("coast-front", cams["coast-front"]))
                for prefix, camera in views:
                    for mode in ["textured", "clay"]:
                        # Preserve the old comparison convention: a static plane accompanies these site views in both modes.
                        im, meta = snapshot(r, full["r2"], prefix + "-new-" + mode, {**camera, "mode": mode}, inputs["r2"], site, "r2",
                            publication_role="current candidate", historical_comparison_side="unchanged rejected 47-page geometry")
                        report["images"][meta["image"]] = meta
                d = details["sites"][site]["camera"]
                for view, target in [("eye", d["normal_target_m"]), ("foot", d["foot_target_m"])]:
                    camera = {"eye": d["eye_m"], "target": target, "fov": d["horizontal_fov_degrees"]}
                    im, meta = snapshot(r, full["r2"], f"site-detail-{site}-{view}-new", camera, inputs["r2"], site, "r2",
                        publication_role="current candidate", matched_pair_camera=True,
                        historical_comparison_side="unchanged rejected 47-page geometry")
                    report["images"][meta["image"]] = meta
                # The previous geometry-comparison section charts remain useful;
                # update their candidate labels and exact source provenance only.
                old_path = REPO / "docs/experience-design/owner-reviews/supplement/d01-landscape/terrain" / (site + "-new.bbmodel")
                new_path = OUT / "models" / (site + "-r2.bbmodel")
                old_tri, old_source = source_tools.source_mesh(old_path)
                new_tri, new_source = source_tools.source_mesh(new_path)
                old_height = source_tools.top_height_map(old_tri)
                new_height = source_tools.top_height_map(new_tri)
                details["sites"][site]["section_and_plan"] = source_tools.section_and_plan(
                    site, source_tools.CONFIG[site], old_tri, new_tri, old_height, new_height, d)
                details["sites"][site]["sources"] = {"old": old_source, "new": new_source}
            save(manifest, report)
    if args.mode in ("refresh", "all"):
        if "futaiwa" in sites:
            figures = module("uv_existing_geometry_sections", HERE / "make_figures.py")
            figures.sections()
        synchronize_existing_manifests(report, details)
    print("Saved", manifest, "images", len(report["images"]), "sections", len(report["sections"]), flush=True)


if __name__ == "__main__":
    main()
