"""Build the D01 landscape review from the saved page register and image sources."""
from io import BytesIO
from pathlib import Path
import argparse
import json

import fitz
from fontTools import subset
from fontTools.ttLib import TTCollection

HERE = Path(__file__).resolve().parent
PAPER = (.965, .969, .943)
INK = (.09, .17, .15)
MUTED = (.29, .36, .33)
ACCENT = (.08, .36, .28)
LINE = (.75, .79, .73)
WARNING = (.55, .25, .12)
WIDTH, HEIGHT = 960, 720


def font(weight, characters):
    collection = TTCollection('/usr/share/fonts/opentype/noto/NotoSansCJK-' + weight + '.ttc', lazy=True)
    face = collection.fonts[0]
    for candidate in collection.fonts:
        names = [n.toUnicode() for n in candidate['name'].names if n.nameID == 1]
        if 'Noto Sans CJK JP' in names:
            face = candidate
            break
    options = subset.Options(retain_gids=True)
    selector = subset.Subsetter(options=options)
    selector.populate(text=characters)
    selector.subset(face)
    buffer = BytesIO()
    face.save(buffer)
    return fitz.Font(fontbuffer=buffer.getvalue())


class Book:
    def __init__(self, register):
        self.register = register
        self.doc = fitz.open()
        characters = ''.join(chr(n) for n in range(32, 127)) + json.dumps(register, ensure_ascii=False) + '0123456789 / 原本 判定票 全景 設計見本 採用待ち 実機未検証 目次 比較履歴 下書き'
        self.fonts = [font('Regular', characters), font('Bold', characters)]
        self.drawn_text = []

    def text(self, page, xy, message, size=14, bold=False, color=INK):
        face = self.fonts[int(bold)]
        name = 'D01Bold' if bold else 'D01Regular'
        page.insert_font(fontname=name, fontbuffer=face.buffer)
        width = face.text_length(message, fontsize=size)
        if xy[0] < 0 or xy[0] + width > WIDTH - 20 or xy[1] > HEIGHT - 15:
            raise ValueError(('Text exceeds page', page.number + 1, message, xy, width))
        page.insert_text(xy, message, fontname=name, fontsize=size, color=color)
        self.drawn_text.append({'page': page.number + 1, 'text': message, 'x': xy[0], 'y': xy[1], 'width': width})

    def paragraph(self, page, xy, message, width=876, size=14, leading=23, color=INK):
        line = ''
        y = xy[1]
        for character in message:
            if character == '\n' or self.fonts[0].text_length(line + character, fontsize=size) > width:
                self.text(page, (xy[0], y), line, size, color=color)
                line = '' if character == '\n' else character
                y += leading
            else:
                line += character
        if line:
            self.text(page, (xy[0], y), line, size, color=color)
            y += leading
        return y

    def page(self, title, section, status='設計見本・採用待ち'):
        page = self.doc.new_page(width=WIDTH, height=HEIGHT)
        page.draw_rect(page.rect, fill=PAPER, color=None)
        self.text(page, (34, 27), 'LifeRP  /  D01  /  ' + section, 11, color=MUTED)
        self.text(page, (34, 68), title, 25, bold=True)
        self.text(page, (34, 697), '全景で判定  /  ' + status + '  /  実機未検証', 10, color=WARNING if '下書き' in status else MUTED)
        self.text(page, (865, 697), f'{page.number + 1:02d} / {len(self.register["pages"]):02d}', 11, color=MUTED)
        return page

    def image(self, page, relative_path, rectangle):
        path = HERE / relative_path
        if not path.is_file():
            raise FileNotFoundError(path)
        page.insert_image(fitz.Rect(rectangle), filename=str(path), keep_proportion=True)

    def notes(self, page, lines, top=463, size=14, leading=22, gap=9):
        y = top
        for message in lines:
            y = self.paragraph(page, (36, y), message, size=size, leading=leading)
            y += gap
        if y > 680:
            raise ValueError(('Notes exceed page', page.number + 1, y))

    def make_page(self, entry):
        layout = entry.get('layout', 'wide')
        if layout == 'full':
            page = self.doc.new_page(width=WIDTH, height=HEIGHT)
            page.draw_rect(page.rect, fill=PAPER, color=None)
            self.image(page, entry['image'], (18, 14, 942, 674))
            self.text(page, (28, 698), entry.get('status', '設計見本・採用待ち') + '  /  実機未検証', 10, color=MUTED)
            self.text(page, (865, 698), f'{page.number + 1:02d} / {len(self.register["pages"]):02d}', 11, color=MUTED)
            return page
        page = self.page(entry['title'], entry.get('section', '比較'), entry.get('status', '設計見本・採用待ち'))
        if entry.get('subtitle'):
            self.paragraph(page, (36, 101), entry['subtitle'], size=13, leading=20, color=MUTED)
        if layout == 'wide':
            self.image(page, entry['image'], (30, 136, 930, 436))
            self.notes(page, entry.get('notes', []))
        elif layout == 'image':
            self.image(page, entry['image'], (30, 130, 930, 580))
            self.notes(page, entry.get('notes', []), top=610)
        elif layout == 'two':
            self.image(page, entry['images'][0], (32, 126, 472, 426))
            self.image(page, entry['images'][1], (488, 126, 928, 426))
            self.notes(page, entry.get('notes', []), top=462)
        elif layout == 'stack':
            self.image(page, entry['images'][0], (30, 124, 930, 370))
            self.image(page, entry['images'][1], (30, 386, 930, 632))
            self.notes(page, entry.get('notes', []), top=640, size=12, leading=17, gap=3)
        elif layout in ('intro', 'table'):
            widths = entry.get('widths', [240, 636])
            y = entry.get('top', 149)
            row_height = entry.get('row_height', 75)
            for row in entry['rows']:
                page.draw_line((34, y - 15), (926, y - 15), color=LINE, width=.7)
                x = 38
                for index, text in enumerate(row):
                    end_y = self.paragraph(page, (x, y + 5), text, width=widths[index] - 20, size=entry.get('table_font_size',14), leading=22)
                    if end_y > y + row_height:
                        raise ValueError(('Table exceeds row',page.number+1, row,text,end_y,y+row_height))
                    x += widths[index]
                y += row_height
            self.notes(page, entry.get('notes', []), top=y+10)
        else:
            raise ValueError(layout)
        return page

    def build(self, output):
        for entry in self.register['pages']:
            self.make_page(entry)
        source_commit = self.register.get('source_commit')
        for page in self.doc:
            page.insert_link({'kind':fitz.LINK_GOTO,'from':fitz.Rect(20,680,80,716),'page':0})
            if source_commit:
                url = 'https://github.com/mereep11001zzz-sketch/minecraft-liferp/tree/' + source_commit + '/docs/experience-design/owner-reviews/supplement/d01-landscape'
                self.text(page, (720, 697), '原本・判定票', 10, color=ACCENT)
                page.insert_link({'kind':fitz.LINK_URI, 'from':fitz.Rect(714,682,814,708),'uri':url})
        for item in self.register.get('contents_links', []):
            self.doc[0].insert_link({'kind':fitz.LINK_GOTO,'from':fitz.Rect(item['rect']),'page':item['page'] - 1})
        self.doc.set_toc([[1, entry['title'], index + 1] for index, entry in enumerate(self.register['pages'])])
        self.doc.set_metadata({'title':'LifeRP D01 地形・地表・植生・歩行の全景再設計',
                               'author':'LifeRP Design','subject':'設計見本・採用待ち。49頁版は比較履歴。',
                               'keywords':'D01 terrain flora support review'})
        self.doc.save(output, garbage=4, deflate=True)
        (HERE/'book-layout-check.json').write_text(json.dumps({'pages':len(self.doc),'canvas':[WIDTH,HEIGHT],'text':self.drawn_text},ensure_ascii=False,indent=2)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE.parents[1]/'d01-landscape.pdf')
    args = parser.parse_args()
    register = json.loads((HERE/'book.json').read_text())
    Book(register).build(args.output)
