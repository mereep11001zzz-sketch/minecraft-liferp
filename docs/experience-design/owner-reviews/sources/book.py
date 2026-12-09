"""Rebuild the phase comparison books from the archived PDF, editable plates and review-plan.json.
Run with Python 3, PyMuPDF, Pillow, fontTools and the Noto Sans CJK JP regular/bold families.
Pass phase IDs to rebuild selected books. Named destinations are computed from actual page order.
"""

from pathlib import Path
from tempfile import TemporaryDirectory
import json, os, sys
import fitz
from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT.parent
PLAN = json.loads((ROOT / "review-plan.json").read_text())
PHOTO = json.loads((ROOT / "plate-map.json").read_text())
ARCHIVE = fitz.open(DESIGN / "phase-02-comparison.pdf")
for source_page in ARCHIVE:
    source_page.clean_contents(sanitize=True)
W, H = 960, 666
PAPER = (0.985, 0.978, 0.953)
INK = (0.095, 0.17, 0.16)
MUTED = (0.27, 0.35, 0.32)
GREEN = (0.08, 0.34, 0.28)
LINE = (0.78, 0.80, 0.74)
LEAD = {
    "d01": "幹の分岐から葉の付け根へ。足元では、踏める面から露岩の段へ。",
    "d02": "雪が止み、波が引いたあと、岸へ戻れる場所を読む。",
    "d03": "同じ縮尺で枝ぶりを追い、種による差と成長による差を読む。",
    "d05": "灰層、気泡のある岩、緻密な露岩を、採った後の残量まで追う。",
    "d05-v": "動く舌端から、熱が抜けて渡れる固化面までを追う。",
    "d09": "正面の入口が閉じたとき、同じ目的地に届く道を読む。",
    "d19": "同じ車線の左右で、水深と車輪を支える面を確かめる。",
    "d23": "流入口から放流先まで水を追い、供用を戻せる時点を読む。",
    "d25": "朝に渡れた川を、帰りにも渡れるか。本人が運休を知る時刻を追う。",
}
BASE = {
    "d01": [1, 2, 3, 4, 9, 10, 11, 12],
    "d03": [1, 2],
    "d05": [1, 3, 4, 5],
    "d09": [1, 2],
    "d19": [1, 2, 3],
    "d23": [1, 2, 3],
    "d25": [1, 3, 4],
}
JOURNEYS = [
    ("朝も帰りも運航", "徒歩400 m＋渡し", "出発時に便と時刻を確かめて渡しへ。"),
    (
        "朝は運航、帰りは欠航",
        "朝は渡しで学校へ",
        "学校で知れば橋回りの1,020 m。船着き場で知れば、その場から引き直す。",
    ),
    (
        "朝は欠航、帰りは再開",
        "高い岸の橋で登校",
        "運航再開を本人が知った時点で、渡しを選べる。",
    ),
    (
        "欠航、橋も閉鎖",
        "今いる岸の安全な場所で待つ",
        "家と学校で別の待機場所を使う。翌朝は同じ区間の新しい状態を確かめる。",
    ),
]


def cjkfont(weight, chars, d):
    file = Path("/usr/share/fonts/opentype/noto") / f"NotoSansCJK-{weight}.ttc"
    ft = TTFont(file, fontNumber=0)
    opts = subset.Options(retain_gids=True)
    ss = subset.Subsetter(options=opts)
    ss.populate(text=chars)
    ss.subset(ft)
    f = d / (weight + ".otf")
    ft.save(f)
    return fitz.Font(fontfile=str(f))


def draw_txt(p, x, y, s, sz=15, bold=False, col=INK):
    face = fonts[bold]
    key = "JPB" if bold else "JPR"
    p.insert_font(fontname=key, fontbuffer=face.buffer)
    p.insert_text((x, y), s, fontsize=sz, fontname=key, color=col)


def wrap(p, x, y, s, width, sz=15, col=INK, bold=False):
    font = fonts[bold]
    line = ""
    lh = sz * 1.65
    for c in str(s):
        if c == "\n" or (line and font.text_length(line + c, fontsize=sz) > width):
            draw_txt(p, x, y, line, sz, bold, col)
            y += lh
            line = ""
        if c != "\n":
            line += c
    if line:
        draw_txt(p, x, y, line, sz, bold, col)
        y += lh
    return y


def link(p, rect, n):
    p.insert_link(
        {
            "kind": fitz.LINK_GOTO,
            "from": fitz.Rect(rect),
            "page": n,
            "to": fitz.Point(0, 0),
        }
    )


def lines(p, y):
    p.draw_line((35, y), (W - 35, y), color=LINE, width=0.7)


def basepg(doc, owner, section, title=None):
    p = doc.new_page(width=W, height=H)
    p.draw_rect(p.rect, color=None, fill=PAPER)
    draw_txt(p, 35, 33, "LifeRP   /   " + owner.upper(), 14, True, GREEN)
    draw_txt(p, 185, 32, section, 13, False, MUTED)
    lines(p, 46)
    if title:
        draw_txt(p, 35, 94, title, 29, True)
    return p


TARGETS = {
    "d02-wave-1.jpg": ["wave"],
    "d02-wave-2.jpg": ["wave", "wave-return"],
    "d02-contact-water.png": ["contact-water"],
    "d05-layers.png": ["strata", "lot"],
    "d09-access.png": ["entrance"],
    "d19-road.png": ["wheel", "brake"],
    "d23-recovery.png": ["isolate", "recover", "drain", "restore"],
}


def figpage(doc, k, a):
    p = basepg(doc, k, "代表見本　／　同条件の比較", a["title"])
    file = ROOT / a["file"]
    rect = fitz.Rect(32, 111, W - 32, 515)
    p.insert_image(rect, filename=str(file), keep_proportion=True)
    lines(p, 528)
    end = wrap(p, 37, 555, a["caption"], W - 74, 15)
    end = wrap(p, 37, end + 4, a["criterion"], W - 74, 14, GREEN)
    assert end < 643, (k, "fig text overflow", a["title"], end)


def oldpage(doc, k, src, n, is91):
    p = basepg(
        doc,
        k,
        (
            "比較履歴　／　統合版 " + str(n) + "頁"
            if is91
            else "既存のフェーズ比較　／　初版 " + str(n) + "頁"
        ),
    )
    s = src[n - 1]
    clip = s.rect + fitz.Rect(0, 0, 0, -(46 if n <= 58 else 38)) if is91 else s.rect
    p.show_pdf_page(fitz.Rect(21, 52, W - 21, 626), src, n - 1, clip=clip)


def tablepage(doc, k, title, rows, colsplit, wid):
    p = basepg(doc, k, "照合条件", title)
    y = 124
    for idx, row in enumerate(rows):
        if idx == 0:
            p.draw_rect(
                fitz.Rect(33, y - 21, W - 33, y + 13),
                color=None,
                fill=(0.90, 0.92, 0.86),
            )
        mx = 0
        for x, w, s in zip(colsplit, wid, row):
            e = wrap(
                p,
                x,
                y,
                s,
                w,
                13 if idx == 0 else 14,
                GREEN if idx == 0 else INK,
                idx == 0,
            )
            mx = max(mx, e)
        lines(p, mx + 2)
        y = mx + 28
    assert y < 655, (k, title, y)


def build(k, v):
    doc = fitz.open()
    ticks = v["tickets"]
    figs = PHOTO.get(k, []) + v["extra_plates"]
    pages = v["pages"][:]
    if k == "d02":
        pages = sorted(pages, key=lambda n: (0 if 64 <= n <= 81 else 1, n))
    elif k not in ["d01", "d03"]:
        pages = sorted(pages, reverse=True)
    elif k == "d01":
        pages = [82] + [n for n in pages if n != 82]
    titles = []
    maps = {"fig": {}, "old": {}, "base": {}, "tickets": {}}
    outline = []
    sections = []

    def start(s):
        sections.append((s, len(doc)))
        outline.append([1, s, len(doc) + 1])

    def note(s, l=2):
        outline.append([l, s, len(doc) + 1])

    def page(name):
        titles.append(name)

    p = basepg(doc, k, "設計レビュー　／　採用待ち", v["title"])
    draw_txt(p, 36, 148, LEAD[k], 20, True)
    y = wrap(p, 36, 198, v["scope"], 855, 16)
    cover = 0
    page("比較の入口")
    outline.append([1, "比較の入口", 1])
    if figs:
        start("代表原本からの比較")
        for a in figs:
            note(a["title"])
            maps["fig"][a["file"]] = len(doc) + 1
            figpage(doc, k, a)
            page(a["title"])
    if k == "d25":
        start("登校と帰宅の四条件")
        tablepage(
            doc,
            k,
            "朝と帰りで、渡しの状態を変える",
            [("運航と橋の条件", "登校", "帰宅")] + JOURNEYS,
            [37, 271, 488],
            [218, 200, 426],
        )
        page("登校と帰宅の四条件")
    if k == "d02":
        start("水と天候の棚卸し")
        rows = json.loads((ROOT / "inventory-summary.json").read_text())
        heads = ("状態", "対象と見える差", "次の照合")
        for part in range(0, len(rows), 4):
            tablepage(
                doc,
                k,
                "既存の図でどこまで判断できるか",
                [heads] + rows[part : part + 4],
                [37, 189, 591],
                [138, 384, 320],
            )
            page("水と天候の棚卸し")
    if pages:
        start("統合版から引き継ぐ比較")
        for n in pages:
            note("統合版 " + str(n) + "頁")
            maps["old"][str(n)] = len(doc) + 1
            oldpage(doc, k, ARCHIVE, n, True)
            page("統合版 " + str(n) + "頁")
    if BASE.get(k):
        start("担当フェーズの既存図")
        with fitz.open(DESIGN / f"phase-{k[1:]}-comparison.pdf") as orig:
            for source_page in orig:
                source_page.clean_contents(sanitize=True)
            for n in BASE[k]:
                note("担当初版 " + str(n) + "頁")
                maps["base"][str(n)] = len(doc) + 1
                oldpage(doc, k, orig, n, False)
                page("担当初版 " + str(n) + "頁")
    start("部位ごとの判定条件")
    tstart = len(doc)
    for i in range(0, len(ticks), 4):
        p = basepg(
            doc, k, "判定条件　／　記入先は担当の判定票", "どの部位を見て判断するか"
        )
        y = 125
        for tk in ticks[i : i + 4]:
            maps["tickets"][tk["id"]] = len(doc)
            draw_txt(p, 38, y, tk["title"], 17, True, GREEN)
            nums = [
                maps["fig"][a["file"]]
                for a in figs
                if tk["id"] in a.get("targets", TARGETS.get(Path(a["file"]).name, []))
            ]
            nums += [maps["old"][str(n)] for n in tk["pages"] if str(n) in maps["old"]]
            pp = "、".join(map(str, dict.fromkeys(nums)))
            y = wrap(p, 38, y + 26, tk["criterion"], 875, 14)
            draw_txt(
                p,
                38,
                y + 4,
                "本冊 " + pp + " 頁" if pp else "本冊の照合条件を参照",
                12,
                False,
                MUTED,
            )
            if nums:
                link(p, (33, y - 12, 930, y + 12), nums[0] - 1)
            lines(p, y + 18)
            y += 47
        assert y < 648, (k, "conditions", y)
        page("部位ごとの判定条件")
    p = doc[0]
    y = 280
    for label, j in sections:
        lines(p, y - 18)
        draw_txt(p, 39, y + 4, label, 16, True)
        draw_txt(p, 825, y + 4, f"{j+1:02d} 頁へ", 15, True, GREEN)
        link(p, [34, y - 18, 923, y + 14], j)
        y += 43
    wrap(p, 38, 560, v["pending"], 862, 15, MUTED)
    for i, p in enumerate(doc):
        lines(p, 632)
        draw_txt(p, 35, 655, "目次", 12, False, GREEN)
        link(p, [32, 635, 84, 663], 0)
        draw_txt(p, 116, 655, "判定条件", 12, False, GREEN)
        link(p, [108, 635, 195, 663], tstart)
        if titles[i].startswith("統合版"):
            draw_txt(
                p,
                248,
                655,
                "図中の頁番号は統合版のもの。現在の判定条件は本冊に収録。",
                11,
                False,
                MUTED,
            )
        draw_txt(p, 846, 655, f"{i+1:02d}  /  {len(doc):02d}", 13, True, GREEN)
    doc.set_toc(outline)
    doc.set_metadata(
        {
            "title": k.upper() + "　" + v["title"],
            "author": "LifeRP 設計",
            "subject": "担当別の比較と判定条件",
        }
    )
    doc.save(ROOT / (k + ".pdf"), garbage=4, deflate=True, deflate_fonts=True)
    doc.close()
    return maps


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        path = Path(tmp)
        chars = (
            Path(__file__).read_text()
            + json.dumps([PLAN, PHOTO], ensure_ascii=False)
            + (ROOT / "inventory-summary.json").read_text()
            + "0123456789"
        )
        fonts = [cjkfont(w, chars, path) for w in ("Regular", "Bold")]
        for k in sys.argv[1:] or PLAN.keys():
            m = build(k, PLAN[k])
            print(k, len(fitz.open(ROOT / (k + ".pdf"))), flush=True)
            (path / (k + ".json")).write_text(json.dumps(m))
            if os.environ.get("LIFERP_PAGE_MAP"):
                target = Path(os.environ["LIFERP_PAGE_MAP"])
                target.mkdir(exist_ok=True)
                (target / (k + ".json")).write_text(json.dumps(m, ensure_ascii=False))
