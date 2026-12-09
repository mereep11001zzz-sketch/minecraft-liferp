"""Append the recovered D01 comparison plates to the fixed 35-page owner PDF."""
from argparse import ArgumentParser
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

import fitz
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from PIL import Image

HERE = Path(__file__).resolve().parent
SOURCE_URL = "https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/design/18-phases-terrain/docs/experience-design/"
PAPER, INK, GREEN = (0.985, 0.978, 0.953), (0.095, 0.17, 0.16), (0.08, 0.34, 0.28)
PLATES = [
    ("tree-leaf-angles.jpg", "4個体の葉層と、その奥に残る空",
     "同じ個体の上下を比較。若木（左から3本目）は水平で段間が開き、見上げると中央が詰まる。",
     "尾根の成木は2頁の通常目線、3頁の真横、4頁の見上げ、5頁の接点拡大で同じ枝を照合する。"),
    ("young-crown-comparison.jpg", "若マツの内側を間引くと、どこに空が戻るか",
     "対ごとに同じカメラ・光・縮尺。丸印は同じ枝の奥。幹・新梢・UVを保ち、22枝群の葉面129枚を間引いた。",
     "左上の密な下枝と右上の開口、下段の横顔を比べる。葉の厚みと先端のつながりは部位別に採用待ち。"),
    ("slope-lateral.jpg", "西側斜面を1.20 m横切る",
     "中央・下段のA。土と露岩の間に短い角張った縁が残る。左の草と土は斜めに入り組む。",
     "足元の白枠内で背景の露出は45コマとも0。上面・岩段は前後同形で、横移動中の実機の縞・足運びは未検証。"),
    ("bank-lateral.jpg", "洗い場の道肩に残る直線を読む",
     "中央・下段のAは乾いた踏み面と砂礫の直線。Bは同じ踏み面と短草の斜線。色境界だけで段に見える。",
     "白枠内の背景露出は45コマとも0。道の位置と支持面を固定し、境界の見え方を判定する。実機の靴底は未検証。"),
]
INDEX_LABEL = "追加比較　葉の奥行き・横移動時の材の境"
FOOTER = ["判定票", "編集原本", "設計書"]
PATHS = ["owner-reviews/d01.md", "owner-reviews/supplement/d01/README.md", "phase-01.md"]
FONTS = Path("/usr/share/fonts/opentype/noto")


def prepare_font(words, dest):
    font = TTFont(FONTS / "NotoSansCJK-Regular.ttc", fontNumber=0)
    cmap = font.getBestCmap()
    mapping = {ord(char): cmap[ord(char)] for char in set(words)}
    glyph_names = [".notdef", *sorted(set(mapping.values()))]
    source = font.getGlyphSet()
    target = FontBuilder(font["head"].unitsPerEm, isTTF=True)
    target.setupGlyphOrder(glyph_names)
    glyphs = {}
    for name in glyph_names:
        pen = TTGlyphPen(None)
        source[name].draw(Cu2QuPen(pen, max_err=1, reverse_direction=True))
        glyphs[name] = pen.glyph()
    target.setupGlyf(glyphs)
    target.setupHorizontalMetrics({name: font["hmtx"][name] for name in glyph_names})
    target.setupHorizontalHeader(ascent=font["hhea"].ascent, descent=font["hhea"].descent)
    target.setupCharacterMap(mapping)
    target.setupNameTable({"familyName":"D01 Review JP", "styleName":"Regular"})
    target.setupOS2()
    target.setupPost()
    target.save(dest)
    return fitz.Font(fontfile=str(dest))


def place_plate(page, jpg):
    # Downsample only the supplementary display copies. Native artwork is linked below.
    with Image.open(HERE / jpg) as image:
        w, h = image.size
        image.thumbnail((1260, 900), Image.Resampling.LANCZOS)
        buf = BytesIO()
        image.save(buf, format="JPEG", quality=70, subsampling=0, optimize=True)
    rect = fitz.Rect(32, 100, 928, 523)
    scale = min(rect.width/w, rect.height/h)
    x, y = (960 - w*scale)/2, rect.y0 + (rect.height - h*scale)/2
    page.insert_image(fitz.Rect(x, y, x+w*scale, y+h*scale), stream=buf.getvalue())
    return x, y, scale


def label_probe(page, frame, point, label, write):
    # Pixel coordinates start at the top-left of the central, corrected frame.
    x0, y0, scale = frame
    x = x0 + (516 + point[0])*scale
    y = y0 + (443 + point[1])*scale
    page.draw_circle((x,y), 4, color=(1,1,1), width=1.3)
    page.draw_line((x-4, y-3), (x-16, y-12), color=(1,1,1), width=1)
    page.draw_rect((x-32,y-23,x-15,y-7), color=None, fill=INK)
    write(page, x-29, y-10, label, 10, (1,1,1))


def append(source, output):
    doc = fitz.open(source)
    if len(doc) != 35:
        raise ValueError("Use the original D01 booklet at 3fe2a48 (35 pages)")
    words = ''.join(t for plate in PLATES for t in plate[1:]) + INDEX_LABEL + ''.join(FOOTER)
    words += "LifeRP / D01　追加比較　設計見本・採用待ち0123456789頁へABCDEFGHIJKLMNOPQRSTUVWXYZ"
    with TemporaryDirectory() as tmp:
        font = prepare_font(words, Path(tmp)/"review.ttf")
        def write(page, x, baseline, value, size, color=INK):
            if x + font.text_length(value, fontsize=size) > 945:
                raise ValueError(f"Text overflows: {value}")
            page.insert_font(fontname="ReviewJP",fontbuffer=font.buffer)
            page.insert_text((x, baseline), value, fontname="ReviewJP", fontsize=size, color=color)

        # Retain all 35 original pages and link annotations. Change just the total in
        # the pagination content stream. Noto uses consecutive GIDs for decimal digits.
        for page in doc:
            xref = page.get_contents()[-1]
            stream = doc.xref_stream(xref)
            if not stream.count(b"000100140016>]TJ") == 1:
                raise ValueError("Unrecognised footer in baseline booklet")
            doc.update_stream(xref, stream.replace(b"000100140016>]TJ", b"00010014001a>]TJ"))

        for idx, (image, heading, note, condition) in enumerate(PLATES, start=36):
            page = doc.new_page(width=960, height=666)
            page.draw_rect(page.rect, color=None, fill=PAPER)
            write(page, 35, 33, "LifeRP / D01　　追加比較　　設計見本・採用待ち", 13, GREEN)
            page.draw_line((35,46),(925,46),color=(.78,.80,.74),width=.7)
            write(page, 35, 85, heading, 24)
            frame = place_plate(page, image)
            if image == "slope-lateral.jpg":
                label_probe(page, frame, (351,262), "A", write)
            if image == "bank-lateral.jpg":
                label_probe(page, frame, (320,83), "A", write)
                label_probe(page, frame, (380,235), "B", write)
            write(page, 35, 552, note, 14)
            write(page, 35, 582, condition, 13, GREEN)
            for x, label, path in zip((35,135,243), FOOTER, PATHS):
                write(page, x, 653, label, 13, GREEN)
                page.insert_link({"kind":fitz.LINK_URI,"from":fitz.Rect(x,633,x+80,662),"uri":SOURCE_URL+path})
            write(page, 846, 653, f"{idx} / 39", 13, GREEN)
        cover = doc[0]
        write(cover, 38, 464, INDEX_LABEL, 16)
        write(cover, 826, 464, "36 頁へ", 14, GREEN)
        cover.insert_link({"kind":fitz.LINK_GOTO,"from":fitz.Rect(34,438,923,476),"page":35})
        doc.save(output, garbage=4, deflate=True)
        doc.close()


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    append(args.source, args.output)
