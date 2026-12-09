"""Overlay registration of the saved return-route points on the same water-eye image."""
from pathlib import Path
from math import radians, tan
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H = 740, 415
EYE = np.array((2.70, .50, 5.30))
AIM = np.array((-.78, -.16, .95))
POINTS = [(.12, -.265, 3.75), (-1.30, .125, .30)]
PAPER = '#f6f6ee'
INK = '#173d37'


def project(point):
    """Inverse of the ray construction in nature.cpp, camera route1, horizontal FOV 77°."""
    forward = (AIM - EYE) / np.linalg.norm(AIM - EYE)
    right = np.cross([0., 1., 0.], forward)
    right /= np.linalg.norm(right)
    up = np.cross(forward, right)
    ray = np.asarray(point) - EYE
    scale = W / (2 * tan(radians(77) / 2) * np.dot(ray, forward))
    return (round(W / 2 + scale * np.dot(ray, right)), round(H / 2 - scale * np.dot(ray, up)))


def font(size, weight='Regular'):
    return ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{weight}.ttc', size)


def ring(draw, center, radius, color):
    x, y = center
    for r, ink, width in [(radius + 3, '#122728', 8), (radius, color, 5)]:
        draw.ellipse((x-r, y-r, x+r, y+r), outline=ink, width=width)
    # Leave the actual terrain sample at the centre visible.
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        draw.line((x+dx*(radius-3), y+dy*(radius-3),
                   x+dx*(radius-10), y+dy*(radius-10)), fill='#162d2c', width=5)


def station_annotation(photo, tile, station):
    cx, cy = project(POINTS[station])
    color = ['#71edff', '#ffd978'][station]
    draw = ImageDraw.Draw(tile)
    ring(draw, (cx, cy), 25, color)
    # Label and leader stay off both the point and the projected ground behind it.
    label_x, label_y = (cx+60, cy-103)
    leader = [(cx+17, cy-19), (label_x+8, label_y+46), (label_x+30, label_y+46)]
    draw.line(leader, fill='#142b2b', width=10, joint='curve')
    draw.line(leader, fill=color, width=5, joint='curve')
    draw.rounded_rectangle((label_x, label_y, label_x+53, label_y+52),
                           radius=7, fill='#132e30', outline=color, width=4)
    draw.text((label_x+27, label_y+25), str(station+3), anchor='mm', font=font(36,'Bold'), fill='white')

    # The two enlargements have the same dimensions and nearest-neighbour scaling.
    crop = photo.crop((cx-49, cy-28, cx+49, cy+28)).resize((245,140),Image.Resampling.NEAREST)
    ix, iy = 13, H-152
    draw.rectangle((ix-4, iy-32, ix+248, iy+143), fill='#133538')
    draw.text((ix+5, iy-32), '中心部　2.5 倍', font=font(21,'Bold'), fill='white')
    tile.paste(crop, (ix,iy))
    ring(draw, (ix+122, iy+70), 29, color)


def main():
    # Exact image rectangle of the upper-right panel in build.py. No camera or scene change.
    photo = Image.open(HERE / 'return-route.jpg').crop((768, 94, 768 + W, 94 + H)).convert('RGB')
    page = Image.new('RGB', (1520, 1034), PAPER)
    draw = ImageDraw.Draw(page)
    steps = [
        ('①　水面目線で低い出口を探す', '赤白標の奥。草の間の砂縁を探す。', None),
        ('②　左の張り出した岩を避ける', '岩の上に上がらず、手前の浅い底へ進む。', None),
        ('③　水中の砂底に接地する', '丸の中心が足元の地盤。水面下 0.265 m。', 0),
        ('④　低い砂で水面を越える', '岸の着地点は草の奥。水面上 0.125 m。', 1),
    ]
    for i, (name, note, station) in enumerate(steps):
        x, y = 12 + 756 * (i % 2), 12 + 513 * (i // 2)
        draw.text((x, y), name, font=font(27, 'Bold'), fill=INK)
        draw.text((x, y+40), note, font=font(21), fill=INK)
        tile = photo.copy()
        mark = ImageDraw.Draw(tile)
        if station is not None:
            station_annotation(photo, tile, station)
        elif i == 1:
            # Bracket a visible high rock face; it is not one of the foot contacts.
            mark.line([(50,155),(90,155),(90,183)], fill='#172b2a', width=12)
            mark.line([(50,155),(90,155),(90,183)], fill='#ffde80', width=6)
            mark.rounded_rectangle((35,79,133,122),radius=6,fill='#193533')
            mark.text((83,100),'高い岩',font=font(23,'Bold'),anchor='mm',fill='white')
            mark.line((74,122,74,150),fill='#fce69a',width=4)
        page.paste(tile, (x, y+82))
    page.save(HERE / 'foot-targets.jpg', quality=92, optimize=True, subsampling=0)


if __name__ == '__main__':
    main()
