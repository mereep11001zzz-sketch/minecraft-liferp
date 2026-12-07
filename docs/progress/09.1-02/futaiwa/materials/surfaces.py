from PIL import Image, ImageDraw
from pathlib import Path
import numpy as np, math, random
N = 64

def paint(palette, kind, r):
    im = Image.new('RGBA', (N, N), palette[1])
    d = ImageDraw.Draw(im)

    def stroke(x, y, shape, color):
        for dx, dy, w, h in shape:
            for ox in (-N, 0, N):
                for oy in (-N, 0, N):
                    d.rectangle((x + dx + ox, y + dy + oy, x + dx + ox + w - 1, y + dy + oy + h - 1), fill=color)
    for n in range(245 if kind in ('leaf', 'pine', 'bark') else 196):
        x, y = (r.randrange(N), r.randrange(N))
        k = r.choice([0, 0, 2, 2, 2, 3])
        w = r.randint(1, 5)
        if kind == 'grass':
            shape = [(0, 0, w, 1), (1, 1, max(1, w - 1), 1)]
        elif kind == 'gravel':
            shape = [(0, 0, w, 2), (1, -1, max(1, w - 2), 1)]
        elif kind == 'rock':
            shape = [(0, 0, w + 2, 1), (2, 1, max(1, w - 1), 1)]
        elif kind == 'bark':
            shape = [(0, 0, 1, w + 3), (1, 3, 1, w)]
        elif kind == 'leaf':
            shape = [(0, 0, 3, 2), (1, -1, 2, 1), (2, 2, 2, 1)]
        elif kind == 'pine':
            shape = [(0, 0, 1, 3), (1, 1, 2, 3), (-1, 1, 1, 1)]
        else:
            shape = [(0, 0, w, 1), (0, 1, max(1, w - 2), 1)]
        stroke(x, y, shape, palette[k])
    if kind in ('leaf', 'pine'):
        for _ in range(88):
            x, y = (r.randrange(N), r.randrange(N))
            stroke(x, y, [(0, 0, r.choice([1, 2, 3]), 1), (0, 1, 1, 1)], (0, 0, 0, 0))
    if kind == 'gravel':
        for i in range(80):
            x, y = (r.randrange(N), r.randrange(N))
            w = r.choice([2, 3, 4, 4])
            stroke(x, y, [(0, 0, w, 2), (1, -1, max(1, w - 2), 1)], palette[0])
            stroke(x, y, [(0, 0, w - 1, 1)], palette[-1])
    return im

def sprite(kind, r):
    im = Image.new('RGBA', (32, 32))
    d = ImageDraw.Draw(im)
    if kind == 'dry':
        colors = ['#737633', '#a4a64e', '#c2b76a', '#8d903e']
        for k in range(11):
            x = r.randrange(5, 28)
            y = r.randrange(9, 24)
            base = r.randrange(7, 25)
            d.polygon([(base - 1, 32), (base + 2, 32), (x + 1, y + 5), (x, y)], fill=r.choice(colors))
            if k % 3 == 0:
                d.line((x, y - 2, x + 1, y + 1), fill='#d2bd76', width=2)
    elif kind == 'fern':
        for k, (x, y) in enumerate([(1, 12), (28, 8), (7, 4), (20, 6), (30, 16)]):
            base = 15
            col = ['#486d3f', '#61834c', '#7b9656', '#547641', '#6a894a'][k]
            d.line((base, 31, x, y), fill=col, width=1)
            for i in range(2, 8):
                t = i / 9
                xx = int(x * (1 - t) + base * t)
                yy = int(y * (1 - t) + 31 * t)
                length = 2 + int(3 * math.sin(t * math.pi))
                d.line((xx - length, yy - 3, xx, yy), fill=col, width=2)
                d.line((xx, yy, xx + length - 1, yy - 4), fill=col, width=2)
    elif kind == 'rush':
        for k in range(9):
            x = r.randint(4, 27)
            yt = r.randint(2, 16)
            xb = x + r.randint(-3, 3)
            col = r.choice(['#6e833d', '#89934c', '#5c743d', '#a3a154'])
            d.line((xb, 32, x, yt), fill=col, width=r.choice([1, 1, 2]))
            if k in (1, 6):
                d.rectangle((x - 1, yt - 1, x, yt + 3), fill='#725c3d')
    elif kind == 'sprout':
        for k in range(13):
            x = r.randrange(2, 31)
            y = r.randrange(13, 27)
            base = r.randrange(7, 26)
            d.polygon([(base - 1, 32), (base + 2, 32), (x, y), (x, y + 2)], fill=r.choice(['#60823b', '#779440', '#8b9f4e', '#537736']))
    return im

def textures():
    r = random.Random(110788)
    colors = [(['#93754f', '#a98259', '#b28d63', '#96794f'], 'dirt'), (['#798f45', '#889d50', '#91a555', '#a0ac60'], 'grass'), (['#9e7959', '#b58d65', '#bb956c', '#a8855a'], 'dirt'), (['#76664c', '#8d7959', '#a08b6a', '#887253'], 'dirt'), (['#8c8979', '#a9a38d', '#9b9783', '#c2b9a1'], 'gravel'), (['#6d716a', '#8a8b7d', '#9e9d8b', '#7f8178'], 'rock'), (['#6c7255', '#838262', '#95916b', '#777b59'], 'dirt'), (['#788342', '#8a914d', '#9d9e5a', '#7e8747'], 'grass'), (['#504b36', '#655d43', '#786e50', '#89815c'], 'bark'), (['#575243', '#706551', '#8b8068', '#625944'], 'bark'), (['#5e5741', '#786b4d', '#8e805c', '#706649'], 'bark'), (['#445f36', '#5b783e', '#6e884c', '#708e4c'], 'leaf'), (['#334f40', '#486449', '#5a7851', '#577454'], 'pine'), (['#466b43', '#5b814c', '#719556', '#71955e'], 'leaf'), (['#74755d', '#8d9274', '#9ca081', '#777d68'], 'rock')]
    tiles = [paint(c, k, r) for c, k in colors] + [sprite(k, r) for k in ['dry', 'fern', 'rush', 'sprout']]
    from tree_shape import tree_tiles
    return tree_tiles(np.stack([np.array(i.resize((N, N), Image.Resampling.NEAREST)) for i in tiles]))
