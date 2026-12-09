"""Build the snow supplement only. Example: python pages.py /tmp/snow-pages.pdf"""
import argparse
import io
from pathlib import Path
from tempfile import TemporaryDirectory

import fitz
from fontTools import subset
from fontTools.ttLib import TTFont
from PIL import Image

HERE = Path(__file__).resolve().parent
FIGURES = [
    ("snow-ground.jpg", "ひと吹きの前後で、どこの砂礫が見えるか", "同じ地面・画角・光で、上段は降雪前と旧着雪式、下段は修正案。①風上、②風下、③継ぎ目を次頁で拡大する。"),
    ("snow-crops.jpg", "風上・風下の積雪と、継ぎ目の両側を分ける", "各列は同じ矩形。突風後の①は砂礫が露出し、②の雪面は地面から96.5 mm。③は辺と両側1/16 mの三点。"),
]
SERIES = "LifeRP  /  D02    水・天候  ／  採用待ち"
FOOTER = "入江の砂礫　同じ地形・光・カメラ"
SRC = "設計比較　／　積雪"
WEB = "https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/design/18-phases-terrain/docs/experience-design/owner-reviews/"


def build(dest):
    paper = (.985, .98, .96)
    ink, green = (.09, .17, .16), (.08, .34, .28)
    with TemporaryDirectory() as tmp, fitz.open() as doc:
        face = TTFont("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", fontNumber=0)
        font_subset = subset.Subsetter(options=subset.Options(retain_gids=True))
        font_subset.populate(text=SERIES+FOOTER+SRC+"頁0123456789"+"".join(t+n for _,t,n in FIGURES))
        font_subset.subset(face)
        font_path = Path(tmp)/"review.otf"
        face.save(font_path)
        for i, (filename, title, note) in enumerate(FIGURES, 92):
            page = doc.new_page(width=960, height=666)
            page.draw_rect(page.rect, fill=paper, color=None)
            page.insert_font(fontname="SnowJP", fontfile=str(font_path))
            def label(x, y, text, size, color=ink):
                page.insert_text((x,y), text, fontsize=size, fontname="SnowJP", color=color)
            label(28,28,SERIES,13,green)
            page.draw_line((28,40),(932,40),color=(.78,.80,.74),width=.7)
            label(28,71,title,24)
            label(28,94,note,13)
            image = Image.open(HERE / filename).convert("RGB")
            image.thumbnail((1280,800),Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            image.save(buf,"JPEG",quality=83,subsampling=0,optimize=True)
            page.insert_image(fitz.Rect(22,101,938,627),stream=buf.getvalue())
            page.draw_line((28,633),(932,633),color=(.78,.80,.74),width=.7)
            label(28,655,FOOTER,12,green)
            label(825,655,f"{i} 頁",13,green)
            page.insert_link({"kind":fitz.LINK_URI,"from":fitz.Rect(28,8,290,38),"uri":WEB+"d02.md#ground-snow"})
            page.insert_link({"kind":fitz.LINK_URI,"from":fitz.Rect(28,638,350,660),"uri":WEB+"supplement/d02-snow/README.md"})
        doc.save(dest,garbage=4,deflate=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    build(parser.parse_args().output)
