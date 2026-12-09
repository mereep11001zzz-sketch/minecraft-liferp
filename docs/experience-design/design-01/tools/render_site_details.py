"""Matched eye/foot views and exact mesh sections for the three fixed-land studies.

Uses saved old-47 and new BBMODEL bytes and the publication's same rasterizer.
Camera selection is shared by each old/new pair; no per-model height adjustment.
"""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFont
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.font_manager import FontProperties, fontManager

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
REPO = OUT.parents[2]
WORK = Path(os.environ.get("P01_WORK", str(REPO/"build/design01-work")))
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
fontManager.addfont(FONT)
FP = FontProperties(fname=FONT)
plt.rcParams.update({"font.family": FP.get_name(), "axes.unicode_minus": False, "font.size": 12})
BG, INK, OLD_COLOR, NEW_COLOR = "#f4f5f1", "#203641", "#b87430", "#147d73"
CONFIG = {
    "estuary": {"name": "河口", "preferred_anchor_xz": [68, 84], "feature_xz": [52, 65], "section_z_m": 84.5,
                "question": "低い堆積棚・侵食側の岸・砂礫舌が、形と材の両方で分かれるか。"},
    "coast": {"name": "砂浜・岩礁", "preferred_anchor_xz": [67, 62], "feature_xz": [91, 52], "section_z_m": 55.5,
              "question": "砂の緩い斜面から、厚い岩棚・割れ・土のくぼみへ変わるか。"},
    "volcano": {"name": "火山の固定地盤", "preferred_anchor_xz": [51, 67], "feature_xz": [34, 85], "section_z_m": 82.5,
                "question": "古い固い張出し・割れ・低い細粒だまりを、色替えに頼らず読めるか。"},
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def save(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2,
                                   default=lambda a: a.tolist() if hasattr(a, "tolist") else str(a))+"\n")


def source_mesh(path):
    doc = json.loads(Path(path).read_text())
    origin = np.array(doc.get("unhandled_root_fields", {}).get("world_origin_m", [0, 0, 0]), float)
    chunks = []
    for e in doc["elements"]:
        if not e.get("visibility", True):
            continue
        if e["type"] != "mesh" or np.any(np.asarray(e.get("rotation", [0, 0, 0]), float)):
            raise ValueError("Only visible meshes with baked rotation are supported")
        for face in e["faces"].values():
            p = np.array([e["vertices"][v] for v in face["vertices"]], float)/16+origin
            for k in range(1, len(p)-1):
                chunks.append(p[[0, k, k+1]])
    tri = np.array(chunks)
    return tri, {"path": str(Path(path).relative_to(REPO)), "sha256": sha(path),
                 "world_origin_m": origin.tolist(), "bounds_m": [tri.min((0, 1)).tolist(), tri.max((0, 1)).tolist()],
                 "triangles": len(tri)}


def top_height_map(triangles):
    """Sample highest saved mesh intersection at each common 1m cell centre."""
    heights = np.full((128, 112), -np.inf)
    for tri in triangles:
        a, b, c = tri[:, [0, 2]]
        u, v = b-a, c-a
        det = u[0]*v[1]-u[1]*v[0]
        if abs(det) < 1e-11:
            continue
        x0, z0 = np.maximum(0, np.ceil(tri[:, [0, 2]].min(0)-.5-1e-8)).astype(int)
        x1, z1 = np.minimum([111, 127], np.floor(tri[:, [0, 2]].max(0)-.5+1e-8)).astype(int)
        if x1 < x0 or z1 < z0:
            continue
        zz, xx = np.mgrid[z0:z1+1, x0:x1+1]
        dx, dz = xx+.5-a[0], zz+.5-a[1]
        s = (dx*v[1]-dz*v[0])/det
        t = (u[0]*dz-u[1]*dx)/det
        inside = (s >= -1e-8) & (t >= -1e-8) & (s+t <= 1+1e-8)
        yy = tri[0, 1] + s*(tri[1, 1]-tri[0, 1]) + t*(tri[2, 1]-tri[0, 1])
        block = heights[z0:z1+1, x0:x1+1]
        block[inside] = np.maximum(block[inside], yy[inside])
    return heights


def choose_camera(old_height, new_height, cfg):
    z, x = np.mgrid[:128, :112].astype(float)
    x += .5; z += .5
    preference = np.array(cfg["preferred_anchor_xz"], float)
    feature = np.array(cfg["feature_xz"], float)
    delta = np.abs(new_height-old_height)
    distance = np.hypot(x-feature[0], z-feature[1])
    pref_distance = np.hypot(x-preference[0], z-preference[1])
    mask = np.isfinite(old_height) & np.isfinite(new_height)
    mask &= (x > 8) & (x < 104) & (z > 8) & (z < 120)
    mask &= (old_height > 60.30) & (new_height > 60.30)
    mask &= (distance >= 12) & (distance <= 46) & (pref_distance <= 26)
    # A single shared point with nearly equal original/candidate ground heights.
    close = mask & (delta <= .10)
    if not close.any():
        close = mask & (delta <= .25)
    if not close.any():
        raise ValueError("No dry common camera point with height mismatch <= 0.25 m")
    score = pref_distance + 20*delta + .04*np.abs(distance-25)
    iz, ix = np.unravel_index(np.argmin(np.where(close, score, np.inf)), close.shape)
    px, pz = float(x[iz, ix]), float(z[iz, ix])
    a, b = float(old_height[iz, ix]), float(new_height[iz, ix])
    eye = np.array([px, max(a, b)+1.62, pz])
    direction = feature-np.array([px, pz])
    dist = np.linalg.norm(direction); direction /= dist
    fx, fz = np.clip(np.floor(feature).astype(int), [0, 0], [111, 127])
    aim_y = float(new_height[fz, fx])+.45
    aim_y = float(np.clip(aim_y, eye[1]-dist*math.tan(math.radians(15)), eye[1]+dist*math.tan(math.radians(15))))
    normal = [float(feature[0]), aim_y, float(feature[1])]
    foot = [float(px+direction[0]*1.10), float(eye[1]-2.10), float(pz+direction[1]*1.10)]
    return {"eye_m": eye.tolist(), "normal_target_m": normal, "foot_target_m": foot,
            "horizontal_fov_degrees": 70, "dimensions_px": [1600, 900],
            "old_ground_at_eye_xz_m": a, "new_ground_at_eye_xz_m": b,
            "old_eye_clearance_m": float(eye[1]-a), "new_eye_clearance_m": float(eye[1]-b),
            "height_difference_at_anchor_m": b-a, "common_plan_range_m": [[0, 112], [0, 128]],
            "selection": "One common dry point; old/new height difference <=0.25m. Eye is 1.62m above the higher of the two saved surfaces and remains identical for both models.",
            "runtime_standing_or_collision_checked": False}


def section_lines(triangles, zcut):
    lines = []
    for tri in triangles:
        if tri[:, 2].min() > zcut or tri[:, 2].max() < zcut:
            continue
        hits = []
        for a, b in zip(tri, np.roll(tri, -1, axis=0)):
            if (a[2] <= zcut < b[2]) or (b[2] <= zcut < a[2]):
                p = a+(b-a)*((zcut-a[2])/(b[2]-a[2]))
                hits.append(p[:2])
        if len(hits) == 2 and np.linalg.norm(hits[0]-hits[1]) > 1e-8:
            aa, bb = hits
            lo, hi = 1.0, 111.0
            if max(aa[0], bb[0]) < lo or min(aa[0], bb[0]) > hi:
                continue
            # Crop at the same inner window, omitting model-boundary sealing faces.
            if abs(bb[0]-aa[0]) > 1e-12:
                ts = sorted([(lo-aa[0])/(bb[0]-aa[0]), (hi-aa[0])/(bb[0]-aa[0])])
                left, right = max(0., ts[0]), min(1., ts[1])
                if right < left:
                    continue
                lines.append([aa+(bb-aa)*left, aa+(bb-aa)*right])
            elif lo < aa[0] < hi:
                lines.append([aa, bb])
    return np.asarray(lines)


def section_and_plan(site, cfg, old_tri, new_tri, old_height, new_height, camera):
    zcut = cfg["section_z_m"]
    old = section_lines(old_tri, zcut)
    new = section_lines(new_tri, zcut)
    fig = plt.figure(figsize=(16, 11), layout="constrained")
    fig.patch.set_facecolor(BG)
    gs = fig.add_gridspec(2, 2, height_ratios=[.95, 1.45])
    section = fig.add_subplot(gs[0, :])
    section.add_collection(LineCollection(old, colors=OLD_COLOR, linewidths=2.0, label="旧47頁候補の保存原本（不採用履歴）"))
    section.add_collection(LineCollection(new, colors=NEW_COLOR, linewidths=1.7, label="P01-R2候補の保存原本"))
    values = np.concatenate([old.reshape(-1, 2)[:, 1], new.reshape(-1, 2)[:, 1]])
    low, high = math.floor(values.min()-1), math.ceil(values.max()+2)
    section.set_xlim(1, 111); section.set_ylim(low, high); section.set_aspect("equal")
    section.grid(alpha=.2)
    section.set_xlabel("X (m)"); section.set_ylabel("Y (m)")
    section.set_title(f"{cfg['name']}｜同じ平面で切った実断面 A-A'：Z = {zcut:.1f} m / 縦横は同じm尺度", fontproperties=FP, fontsize=16)
    section.legend(prop=FP, loc="upper left", framealpha=.93, fontsize=11)
    if site != "volcano":
        section.axhline(60, color="#5080a8", linewidth=1.0, linestyle="--")
        section.text(110, 60+.2, "静止水位の参照 Y=60", ha="right", color="#42698a", fontproperties=FP, fontsize=10)
    vmin = float(min(np.nanmin(old_height), np.nanmin(new_height)))
    vmax = float(max(np.nanmax(old_height), np.nanmax(new_height)))
    axes = [fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]
    px, ey, pz = camera["eye_m"]
    aim = np.array(camera["normal_target_m"])[[0, 2]]
    direction = aim-np.array([px, pz]);direction /= np.linalg.norm(direction)
    for ax, heights, title in zip(axes, [old_height, new_height], ["旧47頁候補：保存原本の地表高", "新P01-R2候補：保存原本の地表高"]):
        im = ax.imshow(heights, origin="lower", extent=[0, 112, 0, 128], vmin=vmin, vmax=vmax, cmap="terrain", interpolation="nearest")
        ax.axhline(zcut, color="#a12756", lw=2, label="同一断面 A-A'")
        ax.scatter([px], [pz], s=68, color="#131f27", edgecolors="white", linewidths=1.2, zorder=5)
        ax.annotate("", xy=(px+direction[0]*14, pz+direction[1]*14), xytext=(px, pz), arrowprops={"color": "#131f27", "width": 2, "headwidth": 8})
        ax.text(2, zcut-1.5, "A", fontweight="bold", color="#a12756")
        ax.text(108, zcut-1.5, "A'", fontweight="bold", color="#a12756")
        ax.set_xlim(0, 112);ax.set_ylim(128, 0);ax.set_aspect("equal")
        ax.set_xlabel("X (m)");ax.set_ylabel("Z (m / south)")
        ax.set_title(title, fontproperties=FP, fontsize=14)
    bar = fig.colorbar(im, ax=axes, shrink=.70, pad=.025)
    bar.set_label("地表高 Y (m) / 旧新共通の色尺度", fontproperties=FP)
    fig.suptitle(cfg["question"], fontproperties=FP, fontsize=17, color=INK)
    fig.supxlabel(f"地表高は保存BBMODELとの鉛直交点から算定。黒点/矢印 = 同じカメラ・向き。外周の封鎖面は共通内側窓X1–111mで除外。\n通常/足元の共通カメラ XYZ = ({px:.2f}, {ey:.6f}, {pz:.2f})m。断面は衝突・歩行・地質物性の実機証拠ではない。", fontproperties=FP, fontsize=10, color=INK)
    path = OUT/"figures"/("site-section-"+site+".png")
    fig.savefig(path, dpi=160, facecolor=BG)
    plt.close(fig)
    return {"image": str(path.relative_to(OUT)), "sha256": sha(path), "plane_z_m": zcut,
            "old_intersection_segments": len(old), "new_intersection_segments": len(new),
            "x_limits_m": [1, 111], "y_limits_m": [low, high], "aspect": "equal", "sample_grid_m": 1,
            "plan_sampling": "Highest saved triangle intersection at every cell centre; no procedural terrain regeneration.",
            "plan_old_finite_cells": int(np.isfinite(old_height).sum()), "plan_new_finite_cells": int(np.isfinite(new_height).sum()),
            "not_a_schematic": True}


def main():
    parser = argparse.ArgumentParser();parser.add_argument("--select-only", action="store_true");args = parser.parse_args()
    src = REPO/"docs/experience-design/owner-reviews/supplement/d01-blockbench/render-review.py"
    spec = importlib.util.spec_from_file_location("site_detail_raster", src)
    rr = importlib.util.module_from_spec(spec);spec.loader.exec_module(rr)
    rr.SCRATCH = WORK;rr.OUT = OUT/"figures"
    rr.OUT.mkdir(exist_ok=True)
    r = rr.Review()
    report = {"version": "P01-R2-20261210", "scope": "Additional matched design renders, not Minecraft captures.",
              "script_sha256": sha(__file__), "renderer_sha256": sha(src), "sites": {},
              "shared": {"light_direction": [-.31, .79, -.41], "ambient": .59, "directional": .46,
                         "fov_horizontal_degrees": 70, "dimensions_px": [1600, 900],
                         "moving_water_weather_lava_or_growth": False, "adoption": "pending", "runtime": "未実施"}}
    for site, cfg in CONFIG.items():
        old_path = REPO/"docs/experience-design/owner-reviews/supplement/d01-landscape/terrain"/(site+"-new.bbmodel")
        new_path = OUT/"models"/(site+"-r2.bbmodel")
        old_tri, old_source = source_mesh(old_path)
        new_tri, new_source = source_mesh(new_path)
        old_height, new_height = top_height_map(old_tri), top_height_map(new_tri)
        if not np.isfinite(old_height).all() or not np.isfinite(new_height).all():
            raise ValueError("Common comparison window has uncovered ground cells: "+site)
        camera = choose_camera(old_height, new_height, cfg)
        print(json.dumps({"site": site, "camera": camera}, ensure_ascii=False), flush=True)
        info = {"title_ja": cfg["name"], "question": cfg["question"], "sources": {"old": old_source, "new": new_source},
                "camera": camera, "images": []}
        report["sites"][site] = info
        if args.select_only:
            continue
        r.inputs = {}; old_array = r.model(old_path); old_inputs = dict(r.inputs)
        r.inputs = {}; new_array = r.model(new_path); new_inputs = dict(r.inputs)
        still_water = r.water(site)
        pairs = [("old", np.concatenate([old_array, still_water]), old_inputs),
                 ("new", np.concatenate([new_array, still_water]), new_inputs)]
        shots = []
        for view, target in [("eye", camera["normal_target_m"]), ("foot", camera["foot_target_m"])]:
            for label, ar, inputs in pairs:
                r.inputs = dict(inputs)
                name = "site-detail-"+site+"-"+view+"-"+label
                shot, meta = r.shot(ar, name, camera["eye_m"], target, fov=70, width=1600, height=900, mode="textured")
                meta.update({"view": view, "comparison_side": label, "site": site,
                             "matched_pair_camera": True, "stand_clearances_m": [camera["old_eye_clearance_m"], camera["new_eye_clearance_m"]],
                             "water_reference": "none" if site == "volcano" else "same static opaque Y=60m plane; no water design change"})
                save(OUT/"figures"/(name+".json"), meta)
                info["images"].append(meta);shots.append((view, label, shot))
        info["section_and_plan"] = section_and_plan(site, cfg, old_tri, new_tri, old_height, new_height, camera)
        # Scratch-only contact sheet for visual inspection of all four views.
        sheet = Image.new("RGB", (1280, 760), BG);draw = ImageDraw.Draw(sheet)
        label_font = ImageFont.truetype(FONT, 18)
        for k, (view, label, shot) in enumerate(shots):
            x, y = (k%2)*640, (k//2)*380
            sheet.paste(shot.resize((640, 360), Image.Resampling.LANCZOS), (x, y+20))
            draw.text((x+10, y), site+" / "+view+" / "+label, font=label_font, fill=INK)
        sheet.save(WORK/("site-detail-inspect-"+site+".png"))
    if not args.select_only:
        save(OUT/"site-detail-manifest.json", report)
    return report


if __name__ == "__main__":
    main()
