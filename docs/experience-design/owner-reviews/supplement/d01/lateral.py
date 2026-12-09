"""Render two registered before/after Blockbench terrain samples in lateral motion.

Run this file with Python 3, NumPy, Pillow, Noto Sans CJK JP and FFmpeg.
Only embedded textures, geometry and paired camera presets in the repository are used.
"""
import base64
import hashlib
import io
import json
import math
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
NATIVE = OUT.parents[2] / 'review-sources' / 'terrain-revision'
SIZE = (496, 310)
FRAMES = 45
FPS = 15
DISTANCE_M = 1.20
DARK = '#182a28'
MUTED = '#b9ccc5'
ROI = (80, 160, 416, 276)  # lower field; wholly inside each 12 m specimen along this path
PALE = '#f4f2e8'


def font(points, bold=False):
    name = 'Bold' if bold else 'Regular'
    return ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{name}.ttc', points)


def unit(vector):
    return vector / np.linalg.norm(vector)


def read_model(stem, origin):
    path = NATIVE / (stem + '.bbmodel')
    model = json.loads(path.read_text())
    textures = [np.array(Image.open(io.BytesIO(base64.b64decode(
        entry['source'].split(',')[1]))).convert('RGB')) for entry in model['textures']]
    tris = []
    light = np.array([-.31, .79, -.41])
    for part in model['elements']:
        assert not np.any(part.get('rotation', [0, 0, 0])) and not np.any(part['origin'])
        for face in part['faces'].values():
            ids = face['vertices']
            assert len(ids) == 3
            world = origin + np.array([part['vertices'][i] for i in ids]) / 16
            uv = np.array([face['uv'][i] for i in ids])
            normal = unit(np.cross(world[1] - world[0], world[2] - world[0]))
            shade = .70 + .34 * max(0, normal @ light)
            tris.append((world, uv, textures[face['texture']], shade))
    return tris, hashlib.sha256(path.read_bytes()).hexdigest()


def clip_near(tri):
    poly = []
    for i in range(3):
        a, b = tri[i], tri[(i + 1) % 3]
        if a[2] >= .06:
            poly.append(a)
        if (a[2] < .06) != (b[2] < .06):
            poly.append(a + (b - a) * ((.06 - a[2]) / (b[2] - a[2])))
    return [np.stack((poly[0], poly[i], poly[i+1])) for i in range(1, len(poly)-1)]


def render(tris, eye, basis, fov):
    width, height = SIZE
    pixels = np.empty((height, width, 3), np.uint8)
    pixels[:] = (191, 79, 170)  # conspicuous diagnostic background
    depth_buffer = np.zeros((height, width))
    focal = .5 * height / math.tan(math.radians(fov/2))
    for world, uv, texture, shade in tris:
        xyz = (world - eye) @ basis.T
        for tri in clip_near(np.column_stack((xyz, uv))):
            depth = tri[:, 2]; inv_depth = 1 / depth
            x = width / 2 + focal * tri[:, 0] * inv_depth
            y = height / 2 - focal * tri[:, 1] * inv_depth
            x0 = max(0, math.floor(x.min())); x1 = min(width, math.ceil(x.max()))
            y0 = max(0, math.floor(y.min())); y1 = min(height, math.ceil(y.max()))
            if x0 >= x1 or y0 >= y1:
                continue
            denom = (y[1]-y[2])*(x[0]-x[2]) + (x[2]-x[1])*(y[0]-y[2])
            if abs(denom) < 1e-7:
                continue
            py, px = np.ogrid[y0:y1, x0:x1]
            dx = px + .5 - x[2]; dy = py + .5 - y[2]
            a = ((y[1]-y[2])*dx + (x[2]-x[1])*dy)/denom
            b = ((y[2]-y[0])*dx + (x[0]-x[2])*dy)/denom
            c = 1-a-b
            z = a*inv_depth[0] + b*inv_depth[1] + c*inv_depth[2]
            existing = depth_buffer[y0:y1, x0:x1]
            keep = (a >= -1e-12) & (b >= -1e-12) & (c >= -1e-12) & (z > existing)
            if not np.any(keep):
                continue
            weights = np.stack((a[keep], b[keep], c[keep]), 1) * inv_depth / z[keep, None]
            u, v = np.floor(weights @ tri[:, 3:]).astype(int).T
            pixel = texture[v % texture.shape[0], u % texture.shape[1]]
            pixels[y0:y1, x0:x1][keep] = np.clip(pixel*shade, 0, 255)
            existing[keep] = z[keep]
    return Image.fromarray(pixels), depth_buffer


def caption(canvas, xy, label, size, color, bold=False):
    ImageDraw.Draw(canvas).text(xy, label, fill=color, font=font(size, bold), anchor='lt')


def still(site_name, chosen, uncovered):
    width, height = SIZE
    board = Image.new('RGB', (width*3 + 40, height*2 + 187), DARK)
    caption(board, (10, 11), f'{site_name}　横移動で地表を読む', 34, PALE, True)
    caption(board, (12, 59), '前後は同じ地表形状・光源・撮影経路。中央の足元視点から左右へ各0.60 m。', 21, MUTED)
    for col, frame in enumerate(chosen):
        x = 10 + col*(width + 10)
        caption(board, (x, 100), ('開始　−0.60 m','中央　0.00 m','終点　＋0.60 m')[col], 20, PALE)
        for row, im in enumerate(frame):
            y = 129 + row*(height+4)
            board.paste(im, (x, y))
            d = ImageDraw.Draw(board)
            if col == 1:
                dx0, dy0, dx1, dy1 = ROI
                d.rectangle((x+dx0,y+dy0,x+dx1-1,y+dy1-1), outline='#edf4e9', width=2)
            d.rectangle((x+7,y+7,x+95,y+37), fill=DARK)
            caption(board, (x+13, y+12), ('修正前','修正案')[row], 19, PALE, True)
    caption(board, (12, height*2+150), f'中央列の白枠を全45コマで検査：背景露出 {uncovered:,} 画素。紫は切出し区画の外。樹影・靴底を含む実機移動は保留。', 19, MUTED)
    return board


def main():
    reg = json.loads((NATIVE/'registration.json').read_text())
    presets = json.loads((NATIVE/'cameras.json').read_text())['views']
    results = {}
    width, height = SIZE
    args = ['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{width*2}x{height+72}',
            '-r',str(FPS),'-i','pipe:0','-an','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT/'lateral.mp4')]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as mov:
        for site, title in [('slope','西側斜面'), ('bank','洗い場の道肩')]:
            preset = presets[site+'-feet']
            center = np.array(preset['eye_xyz_m']); aim = np.array(preset['target_xyz_m'])
            forward = unit(aim-center); right = unit(np.cross(forward, [0,1,0])); up = np.cross(right,forward)
            basis = np.array([right, up, forward])
            models, hashes = zip(*(read_model(s, np.array(reg[site]['origin_xyz_m'])) for s in (site+'-before', site)))
            old_geometry = np.array([t[0] for t in models[0]]); new_geometry = np.array([t[0] for t in models[1]])
            if not np.array_equal(old_geometry, new_geometry):
                raise ValueError(f'{site}: camera comparison requires identical geometry')
            uncovered = 0; max_diff = 0; chosen = []
            for i, shift in enumerate(np.linspace(-DISTANCE_M/2, DISTANCE_M/2, FRAMES)):
                frames = [render(m, center+shift*right, basis, preset['vertical_fov_deg']) for m in models]
                before, after = frames[0][0], frames[1][0]
                depth0, depth1 = frames[0][1], frames[1][1]
                x0, y0, x1, y1 = ROI
                uncovered += int(np.sum(depth1[y0:y1, x0:x1] == 0))
                max_diff = max(max_diff, float(np.max(np.abs(depth0-depth1))))
                if i in (0, FRAMES//2, FRAMES-1):
                    chosen.append((before,after))
                out = Image.new('RGB',(width*2,height+72),DARK)
                caption(out,(12,8),f'{title}　　修正前',22,PALE,True)
                caption(out,(width+12,8),'修正案',22,PALE,True)
                out.paste(before,(0,38)); out.paste(after,(width,38))
                caption(out,(12,height+45),f'横移動　{shift:+.2f} m　｜　固定光・同じ足元視点・地表のみ　　　設計プレビュー　{i+1:02d} / {FRAMES}',17,MUTED)
                mov.stdin.write(out.tobytes())
            still(title, chosen, uncovered).save(OUT/(site+'-lateral.jpg'),quality=94,subsampling=0)
            results[site] = dict(model_sha256=dict(zip(('before','after'),hashes)), path_first_eye_xyz_m=(center-.6*right).tolist(), path_last_eye_xyz_m=(center+.6*right).tolist(),
                path_length_m=DISTANCE_M, frames=FRAMES, fps=FPS, frame_pixels=list(SIZE), roi_xyxy_pixels=list(ROI),
                uncovered_roi_pixels_all_frames=uncovered, max_inverse_depth_delta_all_pixels=max_diff, matched_native_triangles=len(old_geometry))
        mov.stdin.close()
        if mov.wait() != 0:
            raise RuntimeError('FFmpeg failed')
    (OUT/'lateral-check.json').write_text(json.dumps(results, indent=2)+'\n')


if __name__ == '__main__':
    main()
