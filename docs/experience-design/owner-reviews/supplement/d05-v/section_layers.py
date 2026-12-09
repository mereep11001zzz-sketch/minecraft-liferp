"""Draw matched material sections along D (Z=2 m) from the published review CSV."""
import csv
import math
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, ElementTree

HERE = Path(__file__).resolve().parent
W, H = 896, 384
PAPER = '#fbfaf3'
INK = '#223733'
MUTED = '#52625c'
RULE = '#c7c9be'
OLD = '#b4b1a6'
HOT = '#e5b68c'
COLD = '#95b4a6'
RUST = '#8c4a2d'
PINE = '#285d4a'
SX, SY = 111, 76
X0 = 207


def x_at(x):
    return X0 + (x + 1.5) * SX


def y_at(y, base):
    return base - y * SY


def node(parent, tag, **props):
    return SubElement(parent, tag, {k.replace('_', '-'): str(v) for k, v in props.items()})


def line(parent, x1, y1, x2, y2, color, width=1, **props):
    return node(parent, 'line', x1=x1, y1=y1, x2=x2, y2=y2, stroke=color,
                stroke_width=width, **props)


def label(parent, x, y, value, size=13, color=INK, bold=False, anchor='start'):
    t = node(parent, 'text', x=x, y=y, fill=color, font_family='Noto Sans CJK JP',
             font_size=size, font_weight='bold' if bold else 'normal', text_anchor=anchor)
    t.text = value


def trace(points):
    return ' '.join(('M' if i == 0 else 'L') + f'{x:.2f} {y:.2f}' for i, (x, y) in enumerate(points))


def hatch(defs, name, hatch_color, motif):
    p = node(defs, 'pattern', id=name, patternUnits='userSpaceOnUse', width=11, height=11)
    node(p, 'path', d=motif, fill='none', stroke=hatch_color, stroke_width=0.8)


def path(parent, geom, fill='none', stroke='none', width=1, **props):
    return node(parent, 'path', d=geom, fill=fill, stroke=stroke, stroke_width=width, **props)


def step_profile(rows, heights, base):
    result = []
    for i, row in enumerate(rows):
        x, y = x_at(row[0]), y_at(heights[i], base)
        if i:
            result.append((x, result[-1][1]))
        result.append((x, y))
    return result


def arrow(parent, start, end, y, color, terminal=False):
    line(parent, start, y, end, y, color, 1.9)
    sign = 1 if end > start else -1
    if terminal:
        line(parent, end, y-5, end, y+5, color, 2)
    else:
        path(parent, f'M {end-6*sign} {y-3} L {end} {y} L {end-6*sign} {y+3}',
             stroke=color, width=1.8)


def draw(rows):
    root = Element('svg', {'xmlns': 'http://www.w3.org/2000/svg', 'width': str(W), 'height': str(H),
                            'viewBox': f'0 0 {W} {H}', 'role':'img'})
    desc = SubElement(root, 'desc')
    desc.text = '同じ断面D。冷却中の黒い外皮の下には残熱と残流があり、放熱後の上面は両側の古い岩棚へ接続する設計候補。'
    defs = node(root, 'defs')
    hatch(defs, 'rock', '#919285', 'M1 3h5 M7 8h3')
    hatch(defs, 'warm', '#c08358', 'M-2 9L9 -2 M5 13L13 5')
    hatch(defs, 'solid', '#648777', 'M3 1v3 M7 7v2')
    node(root, 'rect', width=W, height=H, fill=PAPER)
    west = next(i for i, r in enumerate(rows) if r[2])
    east = max(i for i, r in enumerate(rows) if r[2]) + 1
    left, right = x_at(rows[west][0]), x_at(rows[east][0])
    x_end = x_at(rows[-1][0])
    for a,b,col,name in [(X0,left,MUTED,'古い西棚'),(left,right,INK,'今回の溶岩体　約4 m'),(right,x_end,MUTED,'古い東棚')]:
        line(root, a+2, 25, b-2, 25, col, 1.6)
        label(root, (a+b)/2, 17, name, 13, col, anchor='middle')
    line(root, 0, 190, W, 190, RULE)
    line(root, 0, 346, W, 346, RULE)
    for stage, base, relcol in [(2,155,3),(3,312,4)]:
        floor = [r[1] for r in rows]
        surface = [r[relcol] for r in rows]
        old_points = step_profile(rows, floor, base)
        profile = trace(old_points + [(x_end,base+17), (X0,base+17)])+'Z'
        path(root, profile, fill=OLD)
        path(root, profile, fill='url(#rock)')
        path(root, trace(old_points), stroke='#686d62', width=1.3)
        group = rows[west:east+1]
        # Samples own their right-hand 1/16 m cell, as in the field renderer.
        top = step_profile(group, surface[west:east]+[surface[east-1]], base)
        bottom = step_profile(group, floor[west:east]+[floor[east-1]], base)
        profile = trace(top+list(reversed(bottom)))+'Z'
        path(root, profile, fill=HOT if stage==2 else COLD)
        path(root, profile, fill='url(#warm)' if stage==2 else 'url(#solid)')
        cap = '#333432' if stage==2 else '#2b594b'
        if stage == 2:
            # Leave the skin open at three sampled troughs to expose the interior in this schematic.
            # These are annotation locations, not a simulated crust thickness or temperature.
            seams = {0.375, 1.25, 3.0625}
            run = []
            for i in range(west, east):
                if rows[i][0] in seams:
                    if run:
                        path(root, trace(run), stroke=cap, width=3.2, stroke_linejoin='round')
                    run = []
                    continue
                y = y_at(surface[i], base)
                run.extend([(x_at(rows[i][0]), y), (x_at(rows[i+1][0]), y)])
            if run:
                path(root, trace(run), stroke=cap, width=3.2, stroke_linejoin='round')
        else:
            path(root, trace(top), stroke=cap, width=1.9, stroke_linejoin='round')
        for xpos in (left, right):
            line(root, xpos, base+5, xpos, base+17, MUTED, 1, stroke_dasharray='2 2')
        if stage==2:
            line(root, left, y_at(floor[west-1],base), left, y_at(surface[west],base), cap, 1.3)
            line(root, right, y_at(surface[east-1],base), right, y_at(floor[east],base), cap, 1.3)
            label(root, 0, 66, '②　冷却中', 20, RUST, True)
            label(root, 0, 94, '割れた外皮が岩棚より高い。', 13.2)
            label(root, 0, 116, '下には残熱と残流がある。', 13.2)
            label(root, 0, 149, '縁から西の退路へ戻る。', 13.2, MUTED)
            px, py = x_at(0.375)+2, y_at(surface[next(i for i,r in enumerate(rows) if r[0]==0.375)],base)
            path(root, f'M {px-25:.1f} 48 H {px-13:.1f} L {px:.1f} {py-2:.1f}', stroke=INK, width=1.1)
            label(root, px-29, 51, '外皮の割れ', 11.5, INK, anchor='end')
            arrow(root,left-8, X0+20, 71, MUTED)
            label(root, (left+X0)/2, 62, '旧退路へ', 11.3, MUTED, anchor='middle')
        else:
            label(root, 0, 225, '③　固化・放熱後', 20, PINE, True)
            label(root, 0, 254, '固化層の上面が両端で', 13.2)
            label(root, 0, 276, '古い岩棚に接続する。', 13.2)
            label(root, 0, 309, '横断は通行条件の成立後。', 13.2, MUTED)
            arrow(root,left-8, X0+20, 222, MUTED)
            label(root, (left+X0)/2, 213, '旧退路へ', 11.3, MUTED, anchor='middle')
            arrow(root,left-7, right+29, 243, PINE)
            label(root, (left+right)/2, 234, '条件成立後の新しい横断', 13, PINE, True, anchor='middle')
    for x, name, pat in [(0,'既存の岩盤','rock'),(162,'未放熱の内部','warm'),(339,'固化した層','solid')]:
        node(root, 'rect', x=x+1, y=357, width=27, height=15, fill={'rock':OLD,'warm':HOT,'solid':COLD}[pat])
        node(root, 'rect', x=x+1, y=357, width=27, height=15, fill=f'url(#{pat})', stroke=MUTED, stroke_width=.7)
        label(root, x+37, 369.5, name, 12.3)
    label(root, 523, 369.5, '黒線は外皮の位置。層の模様は状態を示す。', 12.3, MUTED)
    return ElementTree(root)


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', nargs='?', type=Path, default=HERE/'section-z2.csv')
    parser.add_argument('output', nargs='?', type=Path, default=HERE/'section-layers.svg')
    args = parser.parse_args()
    with args.source.open() as handle:
        rows = [tuple(map(float,row.values())) for row in csv.DictReader(handle)]
    assert len(rows)==97 and math.isclose(rows[1][0]-rows[0][0], 1/16)
    assert all(r[3] >= r[1] and r[4] >= r[1] for r in rows)
    draw(rows).write(args.output, encoding='utf-8', xml_declaration=True)


if __name__ == '__main__':
    main()
