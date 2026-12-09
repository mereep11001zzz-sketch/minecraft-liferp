"""Set inlet review pages from their full-resolution figures. Run with an output PDF path."""
import argparse
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

import fitz
from fontTools import subset
from fontTools.ttLib import TTFont
from PIL import Image

WEB = "https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/design/18-phases-terrain/docs/experience-design/owner-reviews/"
SERIES = "LifeRP  /  D02    水・天候  ／  採用待ち"
HERE = Path(__file__).resolve().parent
ICE = [("post-ice.jpg", "柱元の濡れと薄氷", "上段は柱と水辺が入る距離、下段は足元の寄り。各段で濡れた範囲と光をそろえ、礫の光沢と氷の縁を比べる。")]


def build(output, directory, figures, first_page, footer, anchor):
    ink, green = (.09, .17, .16), (.08, .34, .28)
    with TemporaryDirectory() as temp, fitz.open() as doc:
        face = TTFont("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", fontNumber=0)
        selected = subset.Subsetter(options=subset.Options(retain_gids=True))
        selected.populate(text=SERIES + footer + " 頁0123456789" + "".join(t + n for _, t, n in figures))
        selected.subset(face)
        font_path = Path(temp) / "inlet.otf"
        face.save(font_path)
        for number, (image, title, note) in enumerate(figures, first_page):
            page = doc.new_page(width=960, height=666)
            page.draw_rect(page.rect, fill=(.985, .98, .96), color=None)
            page.insert_font(fontname="InletJP", fontfile=str(font_path))
            for x, y, text, size, color in [(28,28,SERIES,13,green),(28,71,title,24,ink),
                                             (28,94,note,13,ink),(28,655,footer,12,green),
                                             (825,655,f"{number} 頁",13,green)]:
                page.insert_text((x,y), text, fontsize=size, fontname="InletJP", color=color)
            for y in [40,633]:
                page.draw_line((28,y),(932,y),color=(.78,.80,.74),width=.7)
            art = Image.open(directory / image).convert("RGB")
            art.thumbnail((1200,820),Image.Resampling.LANCZOS)
            data = BytesIO()
            art.save(data,"JPEG",quality=80,subsampling=2,optimize=True)
            page.insert_image(fitz.Rect(22,101,938,626),stream=data.getvalue())
            for box, tail in [(fitz.Rect(28,8,290,38),"d02.md#" + anchor),
                               (fitz.Rect(28,637,540,662),"supplement/" + directory.name + "/README.md")]:
                page.insert_link({"kind":fitz.LINK_URI,"from":box,"uri":WEB + tail})
        doc.save(output,garbage=4,deflate=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.output, HERE, ICE, 94, "入り江の前柱　同じ降水・濡れ・照明　上段 61° ／ 下段 43°", "wet-ice")
