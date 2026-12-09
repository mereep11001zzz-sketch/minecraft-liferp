"""Render the two route options on the original p83 camera at section D.

Readers can run this file alongside lava.patch in the design supplement.
The lines are review annotations projected from the design surface, not
navigation or heat simulation. Both stills have zero emissive contribution.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
import sys
import zipfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parents[2] / 'phase-02-volcanic-access-source.zip'
# Same field bounds, grid step and projection as the original p83 overview.
EYE = np.array([-5.9, 3.68, -4.2])
AIM = np.array([1.6, 1.48, 10.2])
ORIGINAL_WH = (1060, 574)
CAMERA_TAN = .71
CROP = (334, 194, 1018, 563)
PANEL_WH = (880, 475)
INK = '#20342f'
PAPER = '#f6f5ed'
GRAY = '#52635c'
OUTLINE = '#26342d'
RETREAT = '#faf7e8'
CROSS = '#ffe093'
HELD = '#f8c597'
# X/Z vertices in metres. The return bends up the old west bank in both states.
# The crossing follows exactly the Z=2 m transect, finishing back on old rock.
START = (-.625, 2.)
RETREAT_PATH = [START, (-1.25, 2.375), (-1.625, 2.875), (-2.375, 3.4375), (-3.125, 3.9375)]
CROSS_PATH = [START, (3.8125, 2.)]


def font(size, bold=False):
    key = 'REVIEW_BOLD_FONT' if bold else 'REVIEW_FONT'
    face = 'Bold' if bold else 'Regular'
    default = f'/usr/share/fonts/opentype/noto/NotoSansCJK-{face}.ttc'
    return ImageFont.truetype(os.environ.get(key, default), size, index=0)


def unit(vec):
    return vec / np.linalg.norm(vec)


def project_path(xz, surface):
    x, z = xz.T
    xi = np.floor((x + 44) * 16).astype(int)
    zi = np.floor((z + 20) * 16).astype(int)
    xyz = np.column_stack([x, surface[zi, xi], z])
    # Lift the line a few centimetres above the sampled upper surface for display.
    xyz[:, 1] += .035
    relative = xyz - EYE
    ahead = unit(AIM - EYE)
    right = unit(np.cross([0., 1., 0.], ahead))
    up = np.cross(ahead, right)
    depth = relative @ ahead
    w, h = ORIGINAL_WH
    factor = w * .5 / CAMERA_TAN / depth
    px = np.column_stack([w*.5 + factor*(relative @ right), h*.5 - factor*(relative @ up)])
    return (px-np.array(CROP[:2]))*np.array(PANEL_WH)/(np.array(CROP[2:])-CROP[:2])


def sample(vertices):
    values = []
    for a, b in zip(vertices, vertices[1:]):
        a, b = np.array(a), np.array(b)
        count = int(np.ceil(np.linalg.norm(b-a)*64))
        values.extend(np.linspace(a, b, count, endpoint=False))
    return np.vstack([*values, vertices[-1]])


def xy(points):
    return [tuple(p) for p in points]


def arrow(draw, points, color):
    tip = points[-1]
    # Average the final tangent over 12 px so a single 1/16-m step
    # does not turn the arrowhead onto a vertical riser.
    i = len(points)-2
    while i and np.linalg.norm(tip-points[i])<14:
        i -= 1
    along = unit(tip-points[i])
    perp = np.array([-along[1], along[0]])
    for length, half, fill in [(27,15,OUTLINE),(21,10,color)]:
        draw.polygon(xy([tip+along*3,tip-along*length+perp*half,tip-along*length-perp*half]),fill=fill)


def route_line(draw, points, color, dashed=False):
    if not dashed:
        draw.line(xy(points), fill=OUTLINE, width=10, joint='curve')
        draw.line(xy(points), fill=color, width=5, joint='curve')
    else:
        # Use cumulative screen distance so dashes retain equal sizes in both axes.
        lengths = np.r_[0, np.cumsum(np.linalg.norm(np.diff(points,axis=0),axis=1))]
        for start in np.arange(0, lengths[-1], 28):
            ticks = np.linspace(start, min(start+19,lengths[-1]),24)
            segment = np.column_stack([np.interp(ticks,lengths,col) for col in points.T])
            draw.line(xy(segment),fill=OUTLINE,width=10,joint='curve')
            draw.line(xy(segment),fill=color,width=5,joint='curve')
    arrow(draw, points, color)


def panel(study, folder, stage):
    name=f'overview-{stage}.ppm'
    study.build(stage, False, name, False)
    surface=np.fromfile(folder/'field.tmp', np.float32).reshape(study.land.shape)
    mask,_=study.shape(stage)
    fallback=sample(RETREAT_PATH)
    cross=sample(CROSS_PATH)
    def footprint(path):
        return mask[np.floor((path[:,1]+20)*16).astype(int),np.floor((path[:,0]+44)*16).astype(int)]
    assert not np.any(footprint(fallback))
    active=footprint(cross)
    assert not active[0] and not active[-1] and np.sum(np.diff(active.astype(int))!=0)==2
    back=project_path(fallback,surface)
    across=project_path(cross,surface)
    pic=Image.open(folder/name).convert('RGB').crop(CROP).resize(PANEL_WH,Image.Resampling.LANCZOS)
    draw=ImageDraw.Draw(pic)
    route_line(draw,back,RETREAT)
    if stage==2:
        route_line(draw,across,CROSS,True)
    else:
        # Place the hold symbol on the raised crust just inside the western contact.
        x,y=project_path(np.array([[0.,2.]]),surface)[0]
        draw.ellipse((x-14,y-14,x+14,y+14),fill=OUTLINE,outline=HELD,width=3)
        for dx in (1,-1):
            draw.line((x-6,y-6*dx,x+6,y+6*dx),fill=HELD,width=4)
    x,y=back[0]
    draw.ellipse((x-8,y-8,x+8,y+8),fill=OUTLINE,outline=RETREAT,width=4)
    return pic


def compose(study, src, output):
    sheet=Image.new('RGB',(1792,650),PAPER)
    d=ImageDraw.Draw(sheet)
    for index,(stage,title,caption) in enumerate([
        (1,'②  冷却中','西の棚で引き返す。× は外皮上の横断保留位置。'),
        (2,'③  固化・放熱後','元の退路を残し、西の棚から東の棚へ横断する案。'),
    ]):
        x=index*912
        d.text((x+3,0),title,font=font(37,True),fill=INK,anchor='lt')
        sheet.paste(panel(study,src,stage), (x,57))
        d.text((x+3,552),caption,font=font(28),fill=INK,anchor='lt')
    d.line((0,610,1792,610),fill='#c9cec4',width=2)
    y=631
    d.ellipse((1,y-8,17,y+8),outline=INK,width=3)
    d.text((29,y),'選択地点（西の既存棚）',font=font(24),fill=GRAY,anchor='lm')
    d.line((431,y,500,y), fill=INK,width=9)
    d.line((431,y,500,y), fill=RETREAT,width=4)
    d.text((515,y),'実線　元からある退路',font=font(24),fill=GRAY,anchor='lm')
    for x in [946,971,996]:
        d.line((x,y,x+18,y),fill=INK,width=9)
        d.line((x,y,x+18,y),fill=CROSS,width=4)
    d.text((1027,y),'破線　放熱後に加わる横断候補（Z = 2 m）',font=font(24),fill=GRAY,anchor='lm')
    sheet.save(output,quality=95,subsampling=0,optimize=True)


def main():
    with TemporaryDirectory() as temp:
        src=Path(temp)/'volcano'
        with zipfile.ZipFile(ARCHIVE) as archive:
            for name in ('volcano/study.py','volcano/view.cpp'):
                archive.extract(name,temp)
        subprocess.run(['patch','--batch','-p0','-i',str(HERE/'lava.patch')],cwd=src,check=True)
        subprocess.run(['g++','-O3','-std=c++17',str(src/'view.cpp'),'-o',str(src/'render')],check=True)
        sys.path.insert(0, str(src))
        import study
        compose(study,src,HERE/'routes.jpg')


if __name__=='__main__':
    main()
