"""Build the wave supplement only. Example: python pages.py /tmp/wave-pages.pdf"""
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
    ("wave-dark-band.jpg", "3.45秒、波頭の右下に残る陰", "左が保存済みの波、右が修正案。飛沫を消し、水面の泡を残した同じ立点・潮位で、暗部の右端をたどる。"),
    ("legacy-sand.jpg", "旧版の砂浜で、波頭の暗い帯を切り分ける", "右上が元図の条件。左列だけに診断用の空中滴を加えた。水面泡と飛沫をともに外した右下でも、帯の幅と向きを追う。"),
    ("legacy-rock.jpg", "旧版の岩岸で、同じ帯を切り分ける", "旧版の波面・陰影・立点は全コマ固定。右列で泡だけを外し、段鼻の先まで暗部が続くかを見比べる。"),
    ("crest-sand.jpg", "修正案の砂浜で、泡と飛沫を一つずつ外す", "3.45 秒の同じ拡大。左上から右上で空中滴、左上から左下で水面泡を外す。右下で波肩から続く曲面を読む。"),
    ("crest-rock.jpg", "修正案の岩岸で、泡と飛沫を一つずつ外す", "砂浜と同じ矩形。手前の白い泡が消える位置と、両方を外しても右側に残る暗部を区別できるか。"),
]
SERIES = "LifeRP  /  D02    水・天候  ／  採用待ち"
FOOTER = "通常波　潮位 0 m　波長 15 m　周期 6 秒"
SRC = "設計比較　／　波"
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
        for i, (filename, title, note) in enumerate(FIGURES, 87):
            page = doc.new_page(width=960, height=666)
            page.draw_rect(page.rect, fill=paper, color=None)
            page.insert_font(fontname="WaveJP", fontfile=str(font_path))
            def label(x, y, text, size, color=ink):
                page.insert_text((x,y), text, fontsize=size, fontname="WaveJP", color=color)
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
            page.insert_link({"kind":fitz.LINK_URI,"from":fitz.Rect(28,8,290,38),"uri":WEB+"d02.md#crest-band"})
            page.insert_link({"kind":fitz.LINK_URI,"from":fitz.Rect(28,638,350,660),"uri":WEB+"supplement/d02-wave/README.md"})
        doc.save(dest,garbage=4,deflate=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    build(parser.parse_args().output)
