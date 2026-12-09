"""Measured plan and equal-scale sections from the saved design fields."""
from pathlib import Path
import csv
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LightSource
from matplotlib.patches import Rectangle
import landforms as land

HERE = Path(__file__).resolve().parent
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
font_manager.fontManager.addfont(FONT)
plt.rcParams.update({"font.family": "Noto Sans CJK JP", "font.size": 13,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.unicode_minus": False, "figure.facecolor": "#f7f6ef",
                     "axes.facecolor": "#f7f6ef"})
INK = "#273d37"
NEW = "#237767"
PROPOSAL = "#b66827"


def clipped_polygon(polygon, axis, edge, minimum):
    output = []
    previous = polygon[-1]
    previous_inside = previous[axis] >= edge if minimum else previous[axis] <= edge
    for current in polygon:
        inside = current[axis] >= edge if minimum else current[axis] <= edge
        if inside != previous_inside:
            ratio = (edge - previous[axis]) / (current[axis] - previous[axis])
            output.append(previous + ratio * (current - previous))
        if inside:
            output.append(current)
        previous, previous_inside = current, inside
    return output


def footprint_support(field, center_x, center_z, half_width=.3):
    maximum = -np.inf
    for iz in range(max(0, int(np.floor(center_z - half_width))), min(127, int(np.floor(center_z + half_width))) + 1):
        for ix in range(max(0, int(np.floor(center_x - half_width))), min(111, int(np.floor(center_x + half_width))) + 1):
            h = field[iz, ix]
            vertices = np.array([[ix, h[0], iz], [ix + 1, h[1], iz], [ix, h[2], iz + 1], [ix + 1, h[3], iz + 1]])
            for indices in [[0, 1, 3], [0, 3, 2]]:
                polygon = list(vertices[indices])
                for axis, edge, minimum in [(0, center_x - half_width, True), (0, center_x + half_width, False),
                                             (2, center_z - half_width, True), (2, center_z + half_width, False)]:
                    if polygon:
                        polygon = clipped_polygon(polygon, axis, edge, minimum)
                if polygon:
                    maximum = max(maximum, max(point[1] for point in polygon))
    return maximum


def route_audit():
    old = land.corners("futaiwa", "old")
    new = land.corners("futaiwa", "new")
    values = []
    for row in land.ROUTE:
        x, z = float(row["x"]), float(row["z"])
        values.append([row["s"], x, z, row["support_y"], footprint_support(old, x, z), footprint_support(new, x, z)])
    table = np.array(values)
    np.savetxt(HERE / "route-contact.csv", table, delimiter=",", fmt="%.9f",
               header="s_m,x_m,z_m,accepted_support_y_m,old_exact_support_y_m,new_visible_footprint_top_y_m", comments="")
    return {"route_length_m": float(table[-1, 0]), "samples": len(table), "footprint_width_m": .6,
            "max_new_visible_minus_old_support_m": float(np.max(np.abs(table[:, 5] - table[:, 4]))),
            "accepted_csv_rounding_and_algorithm_difference_m": float(np.max(np.abs(table[:, 4] - table[:, 3]))),
            "definition": "Maximum height of each original/new triangle clipped to the axis-aligned 0.6 m square footprint",
            "runtime_walk_checked": False}


def shoreline_audit():
    old = land.corners("futaiwa", "old").astype(float)
    new = land.corners("futaiwa", "new").astype(float)
    water = land.BASIN["water"].astype(float)
    rows = []
    for iz, ix in zip(*np.where(land.BASIN["water_kind"] > 0)):
        water_y = np.array([water[iz, ix], water[iz, ix + 1], water[iz + 1, ix], water[iz + 1, ix + 1]])
        points_xz = np.array([[ix, iz], [ix + 1, iz], [ix, iz + 1], [ix + 1, iz + 1]], dtype=float)
        for triangle in [[0, 1, 3], [0, 3, 2]]:
            if not np.isfinite(water_y[triangle]).all():
                continue
            for start, end in zip(triangle, triangle[1:] + triangle[:1]):
                d0, d1 = old[iz, ix, start] - water_y[start], old[iz, ix, end] - water_y[end]
                if d0 * d1 > 0 or d0 == d1:
                    continue
                t = d0 / (d0 - d1)
                xz = points_xz[start] * (1 - t) + points_xz[end] * t
                old_y = old[iz, ix, start] * (1 - t) + old[iz, ix, end] * t
                new_y = new[iz, ix, start] * (1 - t) + new[iz, ix, end] * t
                rows.append([xz[0], xz[1], old_y, new_y, new_y - old_y, ix, iz])
    table = np.unique(np.round(np.array(rows), 9), axis=0)
    np.savetxt(HERE / "shoreline-contact.csv", table, delimiter=",", fmt="%.9f",
               header="x_m,z_m,old_intersection_y_m,new_intersection_y_m,delta_y_m,cell_x,cell_z", comments="")
    max_error = float(np.max(np.abs(table[:, 4])))
    if max_error > 1e-7:
        raise ValueError("A saved water/land intersection moved")
    return {"intersection_endpoints": len(table), "max_old_new_intersection_y_difference_m": max_error,
            "dry_bank_guard_removed": True, "fixed_domain": "Saved wet-cell span vertices and islands inside that span",
            "dynamic_water_verified": False}


def plan():
    z, x = np.mgrid[-48:176.5:.5, -48:160.5:.5]
    y = land.height("futaiwa", "new", x, z)
    shaded = LightSource(315, 48).shade(y, cmap=plt.get_cmap("gist_earth"), vert_exag=1.0, dx=.5, dy=.5, blend_mode="soft")
    figure, ax = plt.subplots(figsize=(13, 11))
    figure.subplots_adjust(left=.08, right=.73, top=.88, bottom=.08)
    ax.imshow(shaded, extent=[-48, 160, 176, -48], origin="upper")
    ax.add_patch(Rectangle((0, 0), 112, 128, fill=False, edgecolor="#f7f6ef", linewidth=2.5))
    ax.add_patch(Rectangle((0, 0), 112, 128, fill=False, edgecolor=INK, linewidth=.9, linestyle="--"))
    ax.plot(land.ROUTE["x"], land.ROUTE["z"], color="#f9ed9e", linewidth=5, solid_capstyle="round")
    ax.plot(land.ROUTE["x"], land.ROUTE["z"], color=INK, linewidth=1)
    for label, xmin, xmax, zz in [("A", 14, 39, 62.2), ("B", 65, 88, 121.5), ("C", 60, 77, 86.5)]:
        ax.plot([xmin, xmax], [zz, zz], color="#c35936", linewidth=2)
        ax.text(xmax + 1, zz, label, weight="bold", color="#a13d24", bbox={"facecolor": "#f7f6ef", "edgecolor": "none", "pad": 2})
    for entry in land.INPUT["futaiwa"]["landform_labels"]:
        xx, zz = entry["xz"]
        ax.scatter(xx, zz, color="#f7f6ef", edgecolor=INK, s=50, zorder=5)
        offset = (-48, 18) if entry["id"] == "F04" else (7, -8)
        ax.annotate(entry["id"], (xx, zz), xytext=offset, textcoords="offset points", color=INK,
                    fontsize=12, weight="bold", bbox={"facecolor": "#f7f6ef", "edgecolor": "none", "pad": 2})
    ax.set_xlabel("X 東向き (m)")
    ax.set_ylabel("Z 南向き (m)")
    ax.set_aspect("equal")
    figure.text(.08, .94, "地形全体と採用道の登録", size=23, color=INK, weight="bold")
    figure.text(.08, .905, "旧測域を囲む隣地まで、尾根と谷をつなげた新可視面", size=14, color=INK)
    entries = ["黄線　採用道 75.694 m", "破線内　旧測域 112 × 128 m", "外周　新しい隣地 48 m", "A　採用道と広い土の肩", "B　南稜と根元J", "C　洗い場と川岸", ""]
    entries.extend(entry["id"] + "  " + entry["name"] for entry in land.INPUT["futaiwa"]["landform_labels"])
    entries.extend(["", "全体を同じm単位で表示。", "隣地は設計候補。", "動的な流水・生育は", "各担当の既存仕様を参照。"])
    figure.text(.75, .84, "\n\n".join(entries), size=11.3, color=INK, va="top", linespacing=1.18)
    figure.savefig(HERE / "landform-plan.png", dpi=160)
    plt.close(figure)


def transect(label, name, xmin, xmax, z, site="futaiwa", mark=None):
    x = np.linspace(xmin, xmax, round((xmax - xmin) * 64) + 1)
    zz = np.full_like(x, z)
    if site == "volcano":
        old = land.sample(land.native_volcano()["support"], (x - 12) * 16, (zz - 8) * 16) + 60
    else:
        old = land.old_support(x, zz)
    new = land.height(site, "new", x, zz)
    proposed = new.copy()
    changed = np.abs(new - old) > .01
    data = np.column_stack([x - x[0], x, zz, old, new, proposed, changed.astype(int)])
    np.savetxt(HERE / f"section-{label.lower()}.csv", data, delimiter=",", fmt="%.7f",
               header="distance_m,x_m,z_m,old_support_y_m,new_visible_y_m,candidate_support_y_m,candidate_change", comments="")
    figure, ax = plt.subplots(figsize=(13, 7))
    figure.subplots_adjust(left=.08, right=.96, bottom=.25, top=.78)
    ax.fill_between(x, np.minimum(old, new) - 1, old, color="#e6e2d8", alpha=.7)
    ax.plot(x, old, color=INK, linewidth=2, label="保存済みの支持面")
    ax.plot(x, new, color=NEW, linewidth=3, label="新しい可視面")
    ax.plot(x, np.where(changed, proposed, np.nan), color=PROPOSAL, linewidth=1.5, linestyle=(0, (4, 4)), label="新可視形に合わせる支持候補")
    if mark:
        for xx, text in mark:
            yy = float(land.height(site, "new", xx, z))
            ax.plot([xx, xx], [yy, yy + 1.5], color=INK, linewidth=.8)
            ax.text(xx, yy + 1.65, text, fontsize=11, ha="center", va="bottom", color=INK,
                    bbox={"facecolor": "#f7f6ef", "edgecolor": "none", "pad": 2})
    if label in ["C", "E", "F"]:
        water_level = float(land.river_reference(z)[1])
        ax.axhline(water_level, color="#4d91aa", linewidth=1.2, linestyle="--")
        ax.text(xmax, water_level - .12, f"基準水面 {water_level:.3f} m", fontsize=10, color="#3c7488", ha="right", va="top")
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(min(old.min(), new.min()) - .75, max(old.max(), new.max()) + 3.)
    ax.set_aspect("equal", adjustable="box")
    ax.grid(color="#b8c0b9", alpha=.4, linewidth=.6)
    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y 標高 (m)")
    figure.text(.08, .92, f"断面 {label}　{name}", size=22, color=INK, weight="bold")
    figure.text(.08, .865, f"Z = {z:g} m　縦横とも1 mを同じ長さで表示　垂直倍率 1.0", size=14, color=INK)
    figure.legend(loc="lower center", bbox_to_anchor=(.52, .085), ncol=3, frameon=False, fontsize=11.5)
    delta = new - old
    maximum = int(np.argmax(np.abs(delta)))
    figure.text(.08, .035, f"可視面と旧支持面の最大差 {delta[maximum]:+.3f} m　X = {x[maximum]:.3f} m。支持候補の採用・実機接地は未検証。", size=11.5, color=INK)
    figure.savefig(HERE / f"section-{label.lower()}.png", dpi=160)
    plt.close(figure)
    return {"label": label, "name": name, "site": site, "z_m": z, "x_range_m": [xmin, xmax],
            "vertical_exaggeration": 1, "max_visible_minus_support_m": float(delta[maximum]), "max_difference_x_m": float(x[maximum])}


def volcanic_retreat():
    # Exact vertices recorded by the already-saved D05-V route study.
    native = np.array([[-.625, 2.], [-1.25, 2.375], [-1.625, 2.875], [-2.375, 3.4375], [-3.125, 3.9375]])
    segment = np.linalg.norm(np.diff(native, axis=0), axis=1)
    cumulative = np.r_[0, np.cumsum(segment)]
    distance = np.linspace(0, cumulative[-1], 129)
    nx = np.interp(distance, cumulative, native[:, 0])
    nz = np.interp(distance, cumulative, native[:, 1])
    x, z = nx + 56, nz + 28
    old = land.sample(land.native_volcano()["support"], (x - 12) * 16, (z - 8) * 16) + 60
    new = land.height("volcano", "new", x, z)
    np.savetxt(HERE / "volcano-retreat.csv", np.column_stack([distance, nx, nz, x, z, old, new]), delimiter=",", fmt="%.8f",
               header="s_m,native_x_m,native_z_m,scene_x_m,scene_z_m,saved_support_y_m,new_visible_y_m", comments="")
    figure, ax = plt.subplots(figsize=(12, 5.4))
    figure.subplots_adjust(left=.1, right=.95, bottom=.22, top=.72)
    ax.plot(distance, old, color=INK, linewidth=2.5, label="元の退路の支持面")
    ax.plot(distance, new, color=NEW, linewidth=2.5, label="同じX/Zにある新可視面")
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlim(0, cumulative[-1])
    ax.set_xlabel("元の退路に沿った距離 (m)")
    ax.set_ylabel("Y 標高 (m)")
    ax.grid(color="#b8c0b9", alpha=.4)
    ax.legend(loc="best", fontsize=10, frameon=False)
    figure.text(.1, .9, "火山の元退路と新しい固定地形", size=22, weight="bold", color=INK)
    figure.text(.1, .82, "原本の5折点をそのまま使用　移動のみ [56, 60, 28] m　垂直倍率 1.0", size=13, color=INK)
    figure.text(.1, .06, f"旧支持面との差は最大 {np.max(np.abs(new-old)):.3f} m。D01固定地形の支持別案として引き渡す。", size=12, color=INK)
    figure.savefig(HERE / "volcano-retreat.png", dpi=160)
    plt.close(figure)
    return {"route_source": "docs/experience-design/owner-reviews/supplement/d05-v/build_routes.py/RETREAT_PATH",
            "native_vertices": native.tolist(), "scene_translation_xyz_m": [56, 60, 28], "length_m": float(cumulative[-1]),
            "max_old_support_new_visible_difference_m": float(np.max(np.abs(new - old))), "runtime_verified": False}


def main():
    route = route_audit()
    shoreline = shoreline_audit()
    plan()
    result = []
    result.append(transect("A", "採用道と広い土の肩", 14, 39, 62.2, mark=[(23.1, "採用道")]))
    result.append(transect("B", "南稜の岩鼻と根元J", 65, 88, 121.5, mark=[(76.5, "根元J")]))
    result.append(transect("C", "洗い場と川岸", 60, 77, 86.5, mark=[(67.35, "採用立点")]))
    result.append(transect("D", "火山の古い棚と溝", 48, 64, 30, "volcano", [(55.375, "元退路の起点")]))
    result.append(transect("E", "陸側の侵食端と背後斜面", 62, 73, 57, mark=[(64, "保存した水際セル端"), (66, "侵食端")]))
    result.append(transect("F", "岸の低い堆積棚と土斜面", 54, 65, 98, mark=[(58, "堆積棚"), (62, "保存した水際セル端")]))
    retreat = volcanic_retreat()
    report = {"route": route, "shoreline": shoreline, "sections": result, "volcano_retreat": retreat,
              "candidate_support_status": "All proposals remain separate from the saved accepted support. Runtime validation pending."}
    (HERE / "section-check.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
