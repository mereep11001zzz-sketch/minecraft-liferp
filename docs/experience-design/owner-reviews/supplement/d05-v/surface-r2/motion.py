"""Design film from the R2 study, using its cameras, three snapshots and surveyed return path."""
import argparse
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import render

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build_routes as routes

FPS = 12
WIDTH, HEIGHT = 1536, 864
DURATION = 14
PAPER = '#f6f3eb'
INK = '#292b29'
SLATE = '#4e5e58'
RUST = '#91442b'
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-{}.ttc'
RESIZE = Image.Resampling.LANCZOS
STAGES = ['流動中', '割れた外皮', '固化・放熱後']


def label(draw, point, value, size, color=INK, bold=False):
    face = 'Bold' if bold else 'Regular'
    key = 'REVIEW_BOLD_FONT' if bold else 'REVIEW_FONT'
    font = ImageFont.truetype(os.environ.get(key, FONT.format(face)), size, index=0)
    draw.text(point, value, anchor='lt', font=font, fill=color)


def model_surface(study, src, state):
    study.build(state, False, 'edge-recorded.ppm', False)
    original = np.fromfile(src / 'field.tmp', np.float32).reshape(study.land.shape)
    mask, thick = study.shape(state)
    heights, off, _, _ = render.surface(study, state, original, mask, thick)
    _, on, _, _ = render.surface(study, state, original, mask, thick, glow=True)
    return mask, heights, [off, on]


def ready_images(plates, motion):
    """Move the R2 liquid tongue along the recorded axis. Do not move either bank."""
    src, study = render.prepare(motion)
    fixed = render.render_land(study)
    ground_color = render.terrain(study, fixed)
    window = render.WINDOW
    bed = study.land[window]
    all_x, all_z = study.x[window], study.z[window]
    occupied, ref_height, state_colors = model_surface(study, src, 0)
    mask = occupied[window]
    thickness = np.where(mask, ref_height - bed, 0.)
    # Geometry samples live at 1/16 m. Advect the tongue along the bend; taper the
    # displacement to zero in the upstream reach. Compensation stays in the deep lobe.
    for offset in range(17, 0, -1):
        dz = offset * render.STEP * (1 - render.unit_interval((all_z - 8) / 10))
        from_z = all_z - dz
        from_x = all_x + study.center(from_z) - study.center(all_z)
        iz = np.rint((from_z - all_z[0, 0]) / render.STEP).astype(int)
        ix = np.rint((from_x - all_x[0, 0]) / render.STEP).astype(int)
        iz = np.clip(iz, 0, mask.shape[0]-1)
        ix = np.clip(ix, 0, mask.shape[1]-1)
        active = mask[iz, ix]
        thick = thickness[iz, ix].copy()
        reserve = active * render.unit_interval((all_z - 12)/3) * render.unit_interval((25-all_z)/4)
        reserve *= render.unit_interval((thick-.45)/.4)
        thick += reserve * (thickness.sum() - thick.sum()) / reserve.sum()
        assert abs(np.sum(thick-thickness) * render.STEP**2) < 0.00001
        assert thick[active].min() > 0
        field = fixed.copy()
        field[window] = np.where(active, bed+thick, fixed[window])
        material = np.zeros(study.land.shape, 'uint8')
        material[window] = active
        for glow, surface_colors in enumerate(state_colors):
            colors = ground_color.copy()
            colors[window] = np.where(active[:, :, None], surface_colors[iz, ix], colors[window])
            render.draw(src, field, colors, 0, 0, motion/f'liquid-{offset}-{glow}.jpg', material)
    # The final advancing frame and the two closed states are the recovered stills themselves.
    for stage in (1, 2):
        mask, heights, _ = model_surface(study, src, stage)
        field = fixed.copy()
        field[window] = np.where(mask[window], heights, fixed[window])
        source = Image.open(plates/f'wide-{stage}-0.jpg').convert('RGB')
        source = source.crop(routes.CROP).resize(routes.PANEL_WH, RESIZE)
        retreat = routes.sample(routes.RETREAT_PATH)
        crossing = routes.sample(routes.CROSS_PATH)
        def on_lava(path):
            return mask[np.floor((path[:,1]+20)*16).astype(int),np.floor((path[:,0]+44)*16).astype(int)]
        assert not on_lava(retreat).any()
        in_flow = on_lava(crossing)
        assert not in_flow[0] and not in_flow[-1] and np.count_nonzero(np.diff(in_flow))==2
        paths = {'retreat':routes.project_path(retreat, field), 'cross':routes.project_path(crossing, field)}
        np.savez(motion/f'routes-{stage}.npz', **paths)
        source.save(motion/f'crop-{stage}.png')


def proof_frame(plates, motion, frame):
    pic = Image.new('RGB', (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(pic)
    label(draw, (36, 25), 'LifeRP  /  火山試験地     D05-V', 22, SLATE)
    label(draw, (1077, 25), '西の岩棚   ｜   同一地形・光・縮尺', 22, SLATE)
    if frame < 8*FPS:
        label(draw, (36, 72), '発光を消しても、三つの面を見分けられるか', 46, bold=True)
        for index, title in enumerate(STAGES):
            x = 36+index*492
            label(draw, (x,148), 'E'+str(index+1)+'   '+title, 29, bold=True)
            offset = max(0, 17-frame//2)
            for row, glow in enumerate((1, 0)):
                path = plates/f'wide-{index}-{glow}.jpg'
                if index == 0 and offset:
                    path = motion/f'liquid-{offset}-{glow}.jpg'
                with Image.open(path) as im:
                    pic.paste(im.resize((477,258),RESIZE),(x,194+row*302))
            label(draw,(x,459),['進行方向に折れた舌端', '板の隙間に残った熱', '沈んでつながった上面'][index],20,SLATE)
        label(draw, (36, 776), '上段  通常発光     ／     下段  発光オフ', 26, RUST, True)
        label(draw, (36, 820), '冊子10–11頁   ｜   E1のみ舌端が進む設計見本。再生時間と冷却時間は独立。', 20, SLATE)
    else:
        label(draw, (36, 72), '西棚に戻る線と、東棚へ渡る候補', 46, bold=True)
        label(draw, (36, 151), 'E2   冷却中', 31, bold=True)
        label(draw, (782, 151), 'E3   固化・放熱後', 31, bold=True)
        seconds = frame/FPS - 8
        for stage, left in ((1,36),(2,782)):
            with Image.open(motion/f'crop-{stage}.png') as crop:
                panel = crop.convert('RGB')
            with np.load(motion/f'routes-{stage}.npz') as path:
                back = path['retreat']
                cross = path['cross']
            ink = ImageDraw.Draw(panel)
            n = min(len(back), int(max(seconds-.5, 0) * len(back) / 1.5))
            if n > 1:
                routes.route_line(ink,back[:n],routes.RETREAT)
            n = min(len(cross), int(max(seconds-2.25, 0) * len(cross) / 1.5))
            if stage==2 and n>2:
                routes.route_line(ink,cross[:n],routes.CROSS,True)
            cx,cy=back[0]
            ink.ellipse((cx-8,cy-8,cx+8,cy+8), fill=routes.OUTLINE, outline=routes.RETREAT,width=3)
            pic.paste(panel.resize((715,386),RESIZE),(left,208))
        label(draw,(36,625),'実線　元からある西棚の退路',28,SLATE,True)
        label(draw,(782,625),'破線　固化後だけの横断候補',28,RUST,True)
        label(draw,(36,700),'○ は同じ西岸の選択地点。右図の破線は、Z＝2 m の断面で両縁の高さがつながる位置。',25)
        label(draw,(36,760),'歩行は実機未検証。支持荷重・残熱・残流・連続した有効幅を確認する。',26,bold=True)
        label(draw,(36,820),'冊子13頁   ｜   発光オフ。両図に同じ切り抜きと拡大率を適用。',20,SLATE)
    return pic


def encode(plates, motion, dest):
    cmd = ['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24',
           '-video_size',f'{WIDTH}x{HEIGHT}','-framerate',str(FPS),'-i','pipe:0','-an','-c:v',
           'libx264','-threads','2','-crf','17','-preset','medium','-pix_fmt','yuv420p',
           '-movflags','+faststart',str(dest)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as encoder:
        last_key = None
        for frame in range(DURATION*FPS):
            key = ('basin',max(0,17-frame//2)) if frame<8*FPS else ('route',frame)
            if key!=last_key:
                pixels = proof_frame(plates,motion,frame).tobytes()
                last_key=key
            encoder.stdin.write(pixels)
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError('Video encoding failed')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plates',type=Path,help='Source views produced by render.py')
    parser.add_argument('motion',type=Path,help='New working directory')
    parser.add_argument('--output',type=Path,default=HERE/'lava-states.mp4')
    args=parser.parse_args()
    args.motion.mkdir(exist_ok=False, parents=True)
    ready_images(args.plates.resolve(), args.motion.resolve())
    encode(args.plates.resolve(), args.motion.resolve(), args.output.resolve())
