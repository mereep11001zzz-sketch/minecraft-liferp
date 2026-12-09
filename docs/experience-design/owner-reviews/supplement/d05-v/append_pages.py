"""Append the four contact-edge review pages to the published D05-V booklet."""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import sys

import fitz
from fontTools import subset
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[1] / "d05-v.pdf"
INK = (0.08, 0.17, 0.16)
GREEN = (0.08, 0.34, 0.28)
GRAY = (0.33, 0.39, 0.37)
PAPER = (0.984, 0.98, 0.953)
COOL = (0.59, 0.26, 0.14)
LINE = (0.80, 0.82, 0.79)


def prepare_font(tmp):
    face = TTFont("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", fontNumber=0)
    limited = subset.Subsetter(options=subset.Options(retain_gids=True))
    limited.populate(text=Path(__file__).read_text() + "0123456789.-")
    limited.subset(face)
    name = tmp / "type.otf"
    face.save(name)
    return str(name)


def write(p, x, y, words, size=14, color=INK):
    p.insert_text((x, y), words, fontsize=size, fontname="VolcanoJP", color=color)


def frame(doc, font, title, caption, number):
    p = doc.new_page(width=960, height=666)
    p.draw_rect(p.rect, color=None, fill=PAPER)
    p.insert_font(fontname="VolcanoJP", fontfile=font)
    write(p, 32, 29, "LifeRP  /  D05-V     追加比較    ·    火山の横断部 D", 14, GREEN)
    write(p, 32, 70, title, 29)
    write(p, 32, 96, caption, 14, GRAY)
    p.draw_line((32, 618), (928, 618), color=LINE)
    for x, label, dest in NAV:
        write(p, x, 644, label, 13, GREEN if dest != int(number) else GRAY)
    write(p, 824, 644, f"追補   {number} / 09", 14, GRAY)
    return p


def compare_images(doc, font):
    p = frame(doc, font, "同じ岩棚から、どこへ足を運ぶか",
              "立点は左岸 X −2.625 m、Z 1.6875 m、眼高は地表 +1.62 m。視線・日照・縮尺・流下域を固定。", "06")
    p.insert_image(fitz.Rect(32,105,928,576), filename=str(HERE/"shelf-contact.jpg"))
    write(p, 32, 600, "②は手前の古い棚へ戻る。③は手前の縁から舌を横切る候補。左右の接続と高さは次頁の同一断面で読む。", 14)


def transect(doc, font):
    p = frame(doc, font, "冷えた面は両岸へどうつながるか",
              "旧83頁の横断線 D、Z = 2 m。両時点で同じ 97 点を 0.0625 m 間隔で採った。高さは共通の基準面から。", "07")
    with (HERE/"section-z2.csv").open() as f:
        rows = [[float(x) for x in row.values()] for row in csv.DictReader(f)]
    def point(x, y):
        return fitz.Point(98 + (x+1.5)*128, 382-y*126)
    for h in (0, .5, 1, 1.5):
        y = point(0,h).y
        p.draw_line((98,y),(866,y),color=LINE,width=.6)
        write(p,54,y+4,f"{h:.1f}",12,GRAY)
    write(p,49,168,"Y (m)",12,GRAY)
    for x in (-1.5,-.5,.5,1.5,2.5,3.5,4.5):
        xp=point(x,0).x
        p.draw_line((xp,382),(xp,388),color=GRAY,width=.8)
        write(p, xp-12, 406, f"{x:.1f}",12,GRAY)
    write(p,880,406,"X (m)",12,GRAY)
    for x,label in [(-.46875,"西の縁"),(3.53125,"東の縁")]:
        xp=point(x,0).x
        p.draw_line((xp,179),(xp,382),color=GRAY,width=.8,dashes="[3 3] 0")
        write(p,xp-22,170,label,13)
    for col,color,width,dash in ((1,GRAY,1.3,"[4 2] 0"),(3,COOL,2.1,None),(4,GREEN,2.4,None)):
        p.draw_polyline([point(row[0],row[col]) for row in rows], color=color, width=width, dashes=dash)
    for x,y,color,label,pattern in [(110,133,COOL,"② 冷却中の上面",None),(367,133,GREEN,"③ 放熱後の上面",None),(628,133,GRAY,"元の地盤","[4 2] 0")]:
        p.draw_line((x,y-4),(x+43,y-4),color=color,width=2.2,dashes=pattern)
        write(p,x+55,y,label,15)
    for x,title,measure,line in [(36,"②  冷却中", "西 ＋0.1614 m　／　東 −0.1673 m","両縁に段。高温の内部と残流があり、既存棚へ戻る。"),
                                  (498,"③  固化・放熱後", "西 0.0000 m　／　東 0.0000 m","両縁で高さがそろう。上面は古い棚から対岸に続く。")]:
        write(p,x,449,title,18)
        write(p,x,478,measure,18,GREEN if x>100 else COOL)
        write(p,x,505,line,13)
    write(p,36,544,"段差は、西から東へ隣接点を渡ったときの上面の高低差。③の両縁間で隣接点の最大高低差は 0.0171 m。",14)
    write(p,36,569,"横断を開く条件は、有効幅・支持荷重・接触温度・下面の残流を同時に満たすこと。実際の横断、熱、摩擦、",14)
    write(p,36,590,"荷重応答、渡り終えて元の棚へ戻る操作は実機未検証。",14)


NAV = [(32, "比較元  3", 3), (145, "岩棚の縁  6", 6), (268, "高さ  7", 7),
       (366, "退路と横断  8", 8), (505, "地表と内部  9", 9)]


def route_views(doc, font):
    p = frame(doc, font, "元の退路と、あとから渡れる横断面",
              "旧83頁の広角の立点に戻り、同じ照明・画角で比較した。両図とも発光オフ。線は経路を読むための注記。", "08")
    p.insert_image(fitz.Rect(32, 112, 928, 520), filename=str(HERE / "routes.jpg"))
    write(p, 32, 552, "②・③ともに、西側の古い棚に沿って戻れる。②では、対岸へ向かう接触縁で進路が切れる。", 15)
    write(p, 32, 582, "③で加わるのは、西の縁から旧流路を横切って東の棚へ至る面。線を外した見え方は6頁で比べる。", 15)


def material_sections(doc, font):
    p = frame(doc, font, "黒い外皮の下と、固まった横断面",
              "横断線D、Z = 2 m。X −1.5～4.5 m を西から東へ切った。地盤・上面は7頁と同じ97点。", "09")
    with fitz.open(HERE / "section-layers.pdf") as plate:
        p.show_pdf_page(fitz.Rect(32, 111, 928, 523), plate, 0)
    write(p, 32, 552, "黒い線は外皮の位置、斜線は残熱・残流のある内部を示す。旧退路の矢印は西側の既存棚へ戻る向き。", 15)
    write(p, 32, 582, "線幅・模様は模式表示。外皮の厚さ、温度、支持荷重、歩行中の接地は実機で確かめる項目。", 15)


def main():
    path = Path(sys.argv[1]) if len(sys.argv)>1 else BOOK
    out = Path(sys.argv[2]) if len(sys.argv)>2 else BOOK
    with fitz.open(path) as doc, TemporaryDirectory() as tmp:
        if len(doc) not in (5, 7, 9):
            raise ValueError("Expected the five-page booklet or a known contact-edge edition.")
        old = [entry for entry in doc.get_toc() if 1<=entry[2]<=5]
        if len(doc)>5:
            if "同じ岩棚から" not in doc[5].get_text():
                raise ValueError("Unknown supplement on page 6.")
            doc.delete_pages(5, len(doc)-1)
        font=prepare_font(Path(tmp))
        compare_images(doc,font)
        transect(doc,font)
        route_views(doc,font)
        material_sections(doc,font)
        for i in range(5, len(doc)):
            for x, _, dest in NAV:
                if dest != i + 1:
                    doc[i].insert_link({"kind": fitz.LINK_GOTO,
                                        "from": fitz.Rect(x, 625, x+95, 650), "page": dest-1})
        doc.set_toc(old+[[1,"同じ岩棚の比較",6],[1,"横断線 D の高さ",7],
                         [1,"既存の退路と新しい横断面",8],[1,"地表と内部の断面",9]])
        with TemporaryDirectory(dir=out.parent) as target:
            staged=Path(target)/"book.pdf"
            doc.save(staged,garbage=3,deflate=True)
            staged.replace(out)


if __name__ == "__main__":
    main()
