"""Hydrate D01 review materials from a pinned official Minecraft client.

Design review only. No mod files, runtime shaders or accepted C/J materials are
changed. Source pixels and pixel-derived material PNGs stay local and ignored.
Only selected texture entries are read from the ZIP. The masks are original
binary shapes; they do not add noise, blur, recolouring or new rock textures.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from zipfile import ZipFile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
JAR_URL = "https://piston-data.mojang.com/v1/objects/4e618f09a0c649dde3fdf829df443ce0b8831e65/client.jar"
JAR_SHA1 = "4e618f09a0c649dde3fdf829df443ce0b8831e65"
MINECRAFT_VERSION = "26.1.2"
PX_PER_M = 16
TILE_PX = 256
GRASS_TINT = (145, 189, 89)  # Fixed review multiplier #91BD59; not a biome simulation.
SPRUCE_TINT = (97, 153, 97)  # Fixed review multiplier #619961.
SOURCES = (
    "stone", "dirt", "coarse_dirt", "dirt_path_top", "grass_block_top",
    "sand", "gravel", "podzol_top", "mud", "clay", "basalt_side",
    "basalt_top", "tuff", "andesite", "oak_log", "oak_log_top",
    "spruce_log", "spruce_log_top", "oak_leaves", "spruce_leaves",
    "grass_block_side", "grass_block_side_overlay",
)
JP_LABELS = {
    "stone": "石", "dirt": "土", "coarse_dirt": "粗い土",
    "dirt_path_top": "土の道・上面", "grass_block_top": "草地・上面",
    "sand": "砂", "gravel": "砂利", "podzol_top": "ポドゾル・上面",
    "mud": "泥", "clay": "粘土", "basalt_side": "玄武岩・側面",
    "basalt_top": "玄武岩・上面", "tuff": "凝灰岩", "andesite": "安山岩",
    "oak_log": "オーク・樹皮", "oak_log_top": "オーク・木口",
    "spruce_log": "トウヒ・樹皮", "spruce_log_top": "トウヒ・木口",
    "oak_leaves": "オーク・葉", "spruce_leaves": "トウヒ・葉",
}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def png(path: Path, image: Image.Image) -> dict:
    image.save(path, format="PNG", optimize=False)
    return {"sha256_png": sha(path.read_bytes()), "sha256_rgba": sha(image.convert("RGBA").tobytes()),
            "width": image.width, "height": image.height}


def tinted(image: Image.Image, rgb: tuple[int, int, int]) -> Image.Image:
    values = np.array(image.convert("RGBA"), dtype=np.uint16)
    values[:, :, :3] = values[:, :, :3] * np.array(rgb, dtype=np.uint16) // 255
    return Image.fromarray(values.astype("uint8"))


def repeat(image: Image.Image, count: int = 16) -> Image.Image:
    return Image.fromarray(np.tile(np.asarray(image.convert("RGBA")), (count, count, 1)))


def make_masks() -> dict[str, tuple[Image.Image, dict]]:
    """Authored coordinates in a 16 m square, with binary 1/16 m pixels.

    These are local material tests, not a world generator or accepted placement.
    Placement must be cropped/oriented to a soil pocket or contact boundary.
    """
    masks = {}

    # White = grass, black = dirt. Broad grass body with unequal tongues and
    # soil-connected openings. Closed grass islands appear only beside the edge.
    grass = Image.new("L", (256, 256), 0)
    gd = ImageDraw.Draw(grass)
    gd.polygon([(0, 0), (143, 0), (143, 18), (134, 18), (134, 36),
                (149, 36), (149, 52), (135, 52), (135, 67), (124, 67),
                (124, 80), (141, 80), (141, 91), (133, 91), (133, 107),
                (124, 107), (124, 117), (136, 117), (136, 129), (128, 129),
                (128, 142), (116, 142), (116, 151), (128, 151), (128, 164),
                (141, 164), (141, 177), (132, 177), (132, 192), (147, 192),
                (147, 211), (138, 211), (138, 224), (151, 224), (151, 240),
                (143, 240), (143, 255), (0, 255)], fill=255)
    gd.polygon([(113, 57), (127, 57), (127, 62), (133, 62), (133, 71),
                (121, 71), (121, 66), (113, 66)], fill=0)
    gd.polygon([(108, 124), (118, 124), (118, 120), (132, 120),
                (132, 126), (122, 126), (122, 131), (108, 131)], fill=0)
    gd.polygon([(132, 140), (141, 140), (141, 145), (149, 145),
                (149, 152), (140, 152), (140, 148), (132, 148)], fill=255)
    gd.polygon([(143, 112), (151, 112), (151, 119), (146, 119),
                (146, 123), (138, 123), (138, 117), (143, 117)], fill=255)
    gd.polygon([(124, 202), (135, 202), (135, 207), (141, 207),
                (141, 218), (130, 218), (130, 212), (124, 212)], fill=0)
    masks["grass_into_soil_pocket"] = (grass, {
        "white": "grass_block_top", "black": "dirt",
        "mechanism": "Separate grass tongues and open soil pockets; no gradient or noise. Place only on soil-bearing surfaces.",
        "edge_rule": "Migration band is uneven, approximately 0.25-1.0 m here. This is a comparison hypothesis, not an adopted biome rule.",
        "crop_center_px": [128, 128], "authorship": "Original D01 review mask, ChatGPT, 2026-12-09",
    })

    # White = rock, black = soil. A coherent hard exposure face, with a few
    # abrupt cracks/soil wedges. It intentionally has no softened edge band.
    rock = Image.new("L", (256, 256), 0)
    rd = ImageDraw.Draw(rock)
    rd.polygon([(0, 0), (145, 0), (145, 37), (135, 37), (135, 66),
                (143, 66), (143, 100), (132, 100), (132, 125),
                (120, 125), (120, 153), (127, 153), (127, 180),
                (140, 180), (140, 211), (135, 211), (135, 255), (0, 255)], fill=255)
    rd.polygon([(132, 106), (109, 106), (109, 111), (123, 111),
                (123, 116), (132, 116)], fill=0)
    rd.polygon([(127, 164), (111, 164), (111, 169), (127, 169)], fill=0)
    masks["exposed_rock_hard_edge"] = (rock, {
        "white": "stone", "black": "dirt",
        "mechanism": "Abrupt stone/soil selection. Geometry must supply ledge thickness and fracture depth.",
        "edge_rule": "No global blur. This mask cannot replace a cliff silhouette, contact recess or walk support.",
        "crop_center_px": [128, 128], "authorship": "Original D01 review mask, ChatGPT, 2026-12-09",
    })

    # White = remaining grass, black = path. Unequal patches near the shoulder;
    # no stochastic scatter and no moving the accepted path or plant C.
    trampling = Image.new("L", (256, 256), 0)
    td = ImageDraw.Draw(trampling)
    td.polygon([(0, 0), (84, 0), (84, 24), (97, 24), (97, 42),
                (88, 42), (88, 67), (99, 67), (99, 91), (87, 91),
                (87, 117), (96, 117), (96, 135), (87, 135), (87, 159),
                (101, 159), (101, 181), (90, 181), (90, 213),
                (100, 213), (100, 239), (85, 239), (85, 255), (0, 255)], fill=255)
    clusters = [
        [(105, 20), (115, 20), (115, 28), (124, 28), (124, 39), (109, 39), (109, 34), (105, 34)],
        [(99, 72), (111, 72), (111, 81), (105, 81), (105, 88), (99, 88)],
        [(108, 106), (122, 106), (122, 111), (130, 111), (130, 120), (121, 120), (121, 126), (108, 126)],
        [(134, 123), (143, 123), (143, 132), (136, 132), (136, 137), (130, 137), (130, 130), (134, 130)],
        [(112, 144), (124, 144), (124, 155), (118, 155), (118, 161), (108, 161), (108, 150), (112, 150)],
        [(119, 180), (128, 180), (128, 187), (135, 187), (135, 196), (120, 196)],
        [(105, 217), (119, 217), (119, 228), (113, 228), (113, 236), (105, 236)],
    ]
    for p in clusters:
        td.polygon(p, fill=255)
    masks["trampling_grass_clusters"] = (trampling, {
        "white": "grass_block_top", "black": "dirt_path_top",
        "mechanism": "An open path core with discontinuous grass near its shoulder, without a uniform edge ribbon.",
        "edge_rule": "A visual hypothesis only. Does not alter adopted support, route, C ownership/placement or trampling state simulation.",
        "crop_center_px": [128, 128], "authorship": "Original D01 review mask, ChatGPT, 2026-12-09",
    })
    for name, (mask, info) in masks.items():
        if set(np.unique(np.asarray(mask))) != {0, 255}:
            raise ValueError(f"Non-binary alpha in {name}")
        info.update({"mask_values": [0, 255], "pixel_size_m": 1 / 16,
                     "extent_m": [16, 16], "resample": "nearest", "noise": False, "gradient": False})
    return masks


FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"


def font(size: int, bold: bool = False):
    path = BOLD if bold else FONT
    if not Path(path).is_file():
        path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(path, size, index=0)


INK = (33, 45, 42)
MUTED = (78, 93, 86)
BG = (247, 246, 239)
GREEN = (43, 100, 69)
RED = (157, 53, 48)


def text(draw, xy, value, size=24, bold=False, fill=INK):
    draw.text(xy, value, font=font(size, bold), fill=fill)


def tile_grid(canvas, draw, tile, x, y, pixels_per_m=64, count=3):
    out = repeat(tile, count).resize((pixels_per_m * count, pixels_per_m * count), Image.Resampling.NEAREST)
    checker = Image.new("RGBA", out.size, (226, 226, 219, 255))
    cd = ImageDraw.Draw(checker)
    for row in range(0, out.height, 16):
        for col in range(0, out.width, 16):
            if (row // 16 + col // 16) % 2:
                cd.rectangle((col, row, col + 15, row + 15), fill=(242, 242, 235, 255))
    checker.alpha_composite(out)
    canvas.paste(checker.convert("RGB"), (x, y))
    # Thin external ticks show metre intervals without hiding texture seams.
    draw.rectangle((x-1, y-1, x+out.width, y+out.height), outline=(135, 146, 135), width=1)
    for k in range(count + 1):
        draw.line((x+k*pixels_per_m, y+out.height+2, x+k*pixels_per_m, y+out.height+9), fill=MUTED, width=2)


def cube_scale(draw, tile, origin=(1770, 90), unit=3):
    """Pixel-exact diagram of a one-metre cube; not a rendered model test."""
    a = np.asarray(tile.convert("RGB"))
    cx, cy = origin
    def top(x, z): return (cx + unit*(x-z), cy + unit*.5*(x+z))
    def front(x, y):
        p = top(x, 16)
        return (p[0], p[1] + unit*y)
    def side(z, y):
        p = top(16, z)
        return (p[0], p[1] + unit*y)
    for mapping in (front, side, top):
        for y in range(16):
            for x in range(16):
                draw.polygon([mapping(x, y), mapping(x+1, y), mapping(x+1, y+1), mapping(x, y+1)], fill=tuple(a[y, x]))
    text(draw, (cx-92, cy+105), "1 m 立方体（模式図）", 18)


def material_board(out: Path, native: dict[str, Image.Image]) -> dict:
    canvas = Image.new("RGB", (1920, 1510), BG)
    d = ImageDraw.Draw(canvas)
    text(d, (55, 28), "D01｜バニラの粒・色・反復を先に比べる", 43, True)
    text(d, (57, 88), "公式 26.1.2 の選択画素。各窓は 3 × 3 m、1 m = 16画素。全窓を同じ倍率で表示。", 25)
    text(d, (57, 128), "新しい岩肌・砂の描き直しなし。草・葉だけ固定 tint。これは材の比較図で、実機や全景の合格証明ではない。", 23, fill=MUTED)
    cube_scale(d, native["stone"], (1778, 38), 2.2)
    for index, name in enumerate(SOURCES[:20]):
        col, row = index % 5, index // 5
        x, y = 58 + col * 373, 203 + row * 286
        text(d, (x, y), JP_LABELS[name], 26, True)
        text(d, (x, y+38), name, 20, fill=MUTED)
        tile_grid(canvas, d, native[name], x, y+77, 64, 3)
    d.line((58, 1368, 1858, 1368), fill=(166, 176, 162), width=2)
    text(d, (58, 1387), "粒の尺度・継ぎ目・繰返し模様を判定。斜面と側壁への UV は対応する3D原本で別に検査する。", 25, True)
    text(d, (58, 1432), "grass/oak #91BD59、spruce #619961 を RGB 乗算。生態・季節・D02の色を変更する指定ではない。", 23, fill=MUTED)
    return png(out / "material-reference-board.png", canvas)


def boundary_board(out: Path, native, materials, masks) -> dict:
    canvas = Image.new("RGB", (1920, 1570), BG)
    d = ImageDraw.Draw(canvas)
    text(d, (55, 28), "D01｜境界を一律にぼかさず、役割で分ける", 43, True)
    text(d, (57, 88), "元の画素を選ぶ二値マスク。白黒以外のアルファ、ぼかし、ノイズを使わない。", 25)
    text(d, (57, 130), "比較窓は1・2・4 m幅、いずれも高さ2 m。1 m = 16画素、表示は96 px/mで固定。", 23, fill=MUTED)
    cube_scale(d, native["stone"], (1778, 37), 2.3)
    specs = [
        ("草が土だまりへ入る", "草の舌と土の開口。移行帯の幅を変える。", "grass_soil_pocket", "grass_into_soil_pocket"),
        ("露岩の硬い縁", "一枚の露岩の縁を保持。深さと張出しは造形で作る。", "rock_soil_hard", "exposed_rock_hard_edge"),
        ("踏まれた道端の群", "裸地を残す。草を等間隔の帯へ並べない。", "path_trampling", "trampling_grass_clusters"),
    ]
    for row, (label, desc, matid, maskid) in enumerate(specs):
        y = 208 + row * 297
        text(d, (58, y), f"0{row+1}  {label}", 29, True)
        text(d, (58, y+49), desc, 21)
        m = masks[maskid][0].crop((96, 96, 160, 160)).resize((128, 128), Image.Resampling.NEAREST)
        canvas.paste(m.convert("RGB"), (58, y+99))
        text(d, (204, y+104), "自作マスク", 20, True)
        text(d, (204, y+140), "白＝左材", 19, fill=MUTED)
        text(d, (204, y+170), "黒＝右材", 19, fill=MUTED)
        positions = [(1, 620), (2, 820), (4, 1116)]
        for metres, x in positions:
            width = metres * 16
            sample = materials[matid].crop((128-width//2, 112, 128+width//2, 144))
            sample = sample.resize((96*metres, 192), Image.Resampling.NEAREST)
            canvas.paste(sample.convert("RGB"), (x, y+55))
            text(d, (x, y+12), f"{metres} m / {width}画素", 22, True)
            d.rectangle((x-1, y+54, x+96*metres, y+247), outline=(133, 144, 132), width=1)
            for k in range(metres+1):
                d.line((x+k*96, y+252, x+k*96, y+260), fill=MUTED, width=2)
        fg = masks[maskid][1]["white"]
        bg = masks[maskid][1]["black"]
        tile_grid(canvas, d, native[fg], 1570, y+78, 25, 3)
        tile_grid(canvas, d, native[bg], 1710, y+78, 25, 3)
        text(d, (1570, y+174), "元材 3×3", 18, fill=MUTED)
        text(d, (1570, y+209), f"{fg}", 17, fill=MUTED)
        text(d, (1570, y+235), f"{bg}", 17, fill=MUTED)
    d.line((58, 1115, 1858, 1115), fill=(166, 176, 162), width=2)
    text(d, (58, 1133), "UV の対照｜同じ4 m幅で比較", 30, True)
    stone = repeat(native["stone"], 4).crop((0, 0, 64, 16))
    canvas.paste(stone.resize((512, 128), Image.Resampling.NEAREST).convert("RGB"), (58, 1228))
    canvas.paste(native["stone"].resize((512, 128), Image.Resampling.NEAREST).convert("RGB"), (756, 1228))
    text(d, (58, 1187), "正常：4 m に64画素。元材を反復。", 23, True, GREEN)
    text(d, (756, 1187), "差戻し例：16画素を4 mへ引伸し。", 23, True, RED)
    d.rectangle((754, 1226, 1270, 1358), outline=RED, width=3)
    text(d, (1360, 1193), "無地検査で別に見るもの", 24, True)
    for i, line in enumerate(("棚の厚み・岩の割れ", "土の受け面・通れる幅", "足浮き・埋まり・裏面の穴")):
        text(d, (1360, 1244+i*38), line, 23)
    text(d, (58, 1400), "この図の境界は形を比較する試験片。貼る場所の地形・地層・歩行支持は別の原本データで管理する。", 25, True)
    text(d, (58, 1444), "同じマスクを全立地へ敷詰めない。岩の縁と土の移行帯を同一規則にしない。C・Jの材や配置は変更しない。", 23, fill=MUTED)
    text(d, (58, 1500), "状態：材の再現とマスクの検査用。設計採用待ち／実機未検証。", 24, True)
    return png(out / "boundary-control-board.png", canvas)


def run(client: Path, output: Path):
    with client.open("rb") as f:
        actual_sha1 = hashlib.file_digest(f, "sha1").hexdigest()
    if actual_sha1 != JAR_SHA1:
        raise ValueError(f"Wrong client JAR: {actual_sha1}; expected official {MINECRAFT_VERSION} {JAR_SHA1}")
    with client.open("rb") as f:
        jar_sha256 = hashlib.file_digest(f, "sha256").hexdigest()
    source_dir, tile_dir, mask_dir = [output / x for x in ("source16", "tiles-256", "masks")]
    for path in (output, source_dir, tile_dir, mask_dir):
        path.mkdir(parents=True, exist_ok=True)
    (output / ".gitignore").write_text("# Official Minecraft pixels stay local.\nsource16/\ntiles-256/\n", encoding="utf-8")
    native, source_meta = {}, {}
    with ZipFile(client) as jar:
        for name in SOURCES:
            entry = f"assets/minecraft/textures/block/{name}.png"
            raw = jar.read(entry)  # Selective entry extraction only.
            image = Image.open(io.BytesIO(raw)).convert("RGBA")
            if image.size != (16, 16):
                raise ValueError(f"{entry}: expected 16x16, got {image.size}")
            (source_dir / f"{name}.png").write_bytes(raw)
            source_meta[name] = {"jar_entry": entry, "sha256_png": sha(raw),
                                 "sha256_rgba": sha(image.tobytes()), "size_px": [16, 16],
                                 "path": f"source16/{name}.png", "commit": False}
            native[name] = image
    original = dict(native)
    for name in ("grass_block_top", "grass_block_side_overlay", "oak_leaves"):
        native[name] = tinted(native[name], GRASS_TINT)
    native["spruce_leaves"] = tinted(native["spruce_leaves"], SPRUCE_TINT)
    native["grass_block_side"] = Image.alpha_composite(native["grass_block_side"], native["grass_block_side_overlay"])
    manifest = {
        "schema": "liferp.d01.material-review/1", "status": "design-review-candidate; runtime-unverified",
        "scope": "Terrain/ground material trials only. Adopted path/support and C/J are unchanged.",
        "external_source": {"publisher": "Mojang / Microsoft", "minecraft_version": MINECRAFT_VERSION,
                            "client_jar_url": JAR_URL, "client_jar_sha1": JAR_SHA1,
                            "client_jar_sha256": jar_sha256, "jar_committed": False,
                            "selected_entries_only": True},
        "metric": {"block_m": 1, "native_tile_px": 16, "pixel_size_m": 0.0625,
                   "pixels_per_m": 16, "texture_px": [256, 256], "texture_extent_m": [16, 16],
                   "sampler": "nearest", "repeat_native_tile": [16, 16],
                   "uv_rule": "One .bbmodel UV pixel = one Blockbench length unit = 1/16 m. Do not fit a 16px tile across a longer face."},
        "tints": {
            "grass_oak": {"rgb": list(GRASS_TINT), "hex": "#91BD59", "operator": "floor(sourceRGB*tintRGB/255); preserve alpha", "purpose": "Fixed comparison tint, not a biome/season simulation"},
            "spruce": {"rgb": list(SPRUCE_TINT), "hex": "#619961", "operator": "floor(sourceRGB*tintRGB/255); preserve alpha", "purpose": "Fixed comparison tint"},
        },
        "source_textures": source_meta, "materials": {}, "masks": {}, "review_boards": {},
    }
    materials = {}
    for name, image in native.items():
        repeated = repeat(image)
        materials[name] = repeated
        meta = png(tile_dir / f"{name}.png", repeated)
        tint_id = "grass_oak" if name in ("grass_block_top", "oak_leaves", "grass_block_side_overlay", "grass_block_side") else ("spruce" if name == "spruce_leaves" else None)
        sources = [name] if name != "grass_block_side" else ["grass_block_side", "grass_block_side_overlay"]
        meta.update({"path": f"tiles-256/{name}.png", "source_ids": sources,
                     "repeat": [16, 16], "pixels_per_m": 16, "tint": tint_id,
                     "composition": "alpha overlay, then repeat" if name == "grass_block_side" else "native pixels, optional documented tint, then repeat",
                     "commit": False})
        manifest["materials"][name] = meta
    masks = make_masks()
    variants = {"grass_soil_pocket": "grass_into_soil_pocket",
                "rock_soil_hard": "exposed_rock_hard_edge", "path_trampling": "trampling_grass_clusters"}
    for name, (mask, info) in masks.items():
        meta = png(mask_dir / f"{name}.png", mask)
        meta.update(info)
        meta.update({"path": f"masks/{name}.png", "commit": True, "contains_minecraft_pixels": False})
        manifest["masks"][name] = meta
    for name, mask_id in variants.items():
        mask, info = masks[mask_id]
        fore, back = materials[info["white"]], materials[info["black"]]
        result = Image.composite(fore, back, mask)
        # An exact channel selection, not a blended material: verify all pixels.
        expected = np.where(np.asarray(mask)[:, :, None] == 255, np.asarray(fore), np.asarray(back))
        if not np.array_equal(np.asarray(result), expected):
            raise ValueError(f"Unexpected blended pixel in {name}")
        materials[name] = result
        meta = png(tile_dir / f"{name}.png", result)
        meta.update({"path": f"tiles-256/{name}.png", "foreground_material": info["white"],
                     "background_material": info["black"], "mask_id": mask_id,
                     "composition": "binary selection of untouched (or fixed-tinted) native pixels",
                     "pixels_per_m": 16, "tile_usage": "Local contact trial; do not tile the boundary mask across the world",
                     "commit": False})
        manifest["materials"][name] = meta
    manifest["review_boards"]["vanilla_3x3"] = {"path": "material-reference-board.png", "review_only": True,
                                                     **material_board(output, native)}
    manifest["review_boards"]["boundary_uv"] = {"path": "boundary-control-board.png", "review_only": True,
                                                     **boundary_board(output, native, materials, masks)}
    manifest["verification"] = {
        "official_jar_sha1_matches": True, "native_dimensions_all_16x16": True,
        "native_png_bytes_preserved": True, "mask_alpha_binary": True,
        "composites_are_exact_pixel_selection": True, "no_noise_or_gradient": True,
        "all_materials_256x256": all(img.size == (256, 256) for img in materials.values()),
        "accepted_C_J_changed": False, "runtime_tested": False,
    }
    (output / "material-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"output": str(output), "sources": len(source_meta), "materials": len(materials),
                      "masks": len(masks), "jar_sha1": actual_sha1, "verified": manifest["verification"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client-jar", type=Path, help="Existing verified original Minecraft Java 26.1.2 client")
    parser.add_argument("--out", type=Path, default=HERE / "materials")
    args = parser.parse_args()
    if args.client_jar:
        run(args.client_jar, args.out)
    else:
        with TemporaryDirectory(prefix="liferp-d01-materials-") as tmp:
            jar = Path(tmp) / "client.jar"
            with urlopen(JAR_URL, timeout=60) as src, jar.open("wb") as dst:
                shutil.copyfileobj(src, dst)
            run(jar, args.out)
