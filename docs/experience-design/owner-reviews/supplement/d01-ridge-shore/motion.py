"""Render a synchronized A/B sidestep through the original p.23 camera, at 16 texels/m."""
from argparse import ArgumentParser
import json
import math
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont
import ridge

FPS = 15
PER_SHOT = 45
WIDTH, HEIGHT = 640, 360
HEADER, FOOTER = 46, 54


def path_samples():
    for key, label in [('normal', '樹冠・地表・空'), ('detail', '岩鼻・礫・短草')]:
        source = ridge.R[key]
        origin = np.array(source['eye_xz'])
        aim = np.array(source['target'])
        forward = aim[[0, 2]] - origin
        right = np.array([forward[1], -forward[0]]) / np.linalg.norm(forward)
        for frame in range(PER_SHOT):
            # Stop gently at either end. The middle frame is the printed camera position.
            distance = -.60 * math.cos(math.pi * frame / (PER_SHOT - 1))
            position = origin + right * distance
            yield key, label, frame, distance, {
                'eye_xz': position.tolist(), 'target': source['target'], 'hfov': source['hfov']
            }


def main(terrain, plants, output):
    positions = list(path_samples())
    size = f'{2*WIDTH}x{HEADER+HEIGHT+FOOTER}'
    args = ['ffmpeg','-y','-hide_banner','-loglevel','error','-f','rawvideo',
            '-pix_fmt','rgb24','-s',size,'-framerate',str(FPS),'-i','-',
            '-an','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p',
            '-movflags','+faststart',str(output)]
    small = ImageFont.truetype('NotoSansCJK-Regular.ttc', 18, index=0)
    label_font = ImageFont.truetype('NotoSansCJK-Bold.ttc', 23, index=0)
    frame_pair = Image.new('RGB', (WIDTH*2, HEADER+HEIGHT+FOOTER), '#f5f3e9')
    draw = ImageDraw.Draw(frame_pair)
    draw.text((17,5), 'A　保存版の地表', font=label_font, fill='#344141')
    draw.text((WIDTH+17,5), 'B　露岩と材の境を直した地表',font=label_font,fill='#20533d')
    terrain_checks = {}
    output.parent.mkdir(exist_ok=True, parents=True)
    with subprocess.Popen(args, stdin=subprocess.PIPE) as video:
        def pair(index, version, rgb, depth, materials, rays, eye):
            key, label, frame, distance, source = positions[index]
            pane = 0 if version == 'before' else WIDTH
            frame_pair.paste(Image.fromarray(rgb), (pane, HEADER))
            if version == 'before':
                return
            draw.rectangle((0, HEADER+HEIGHT, WIDTH*2, HEADER+HEIGHT+FOOTER), fill='#f5f3e9')
            draw.text((17,HEADER+HEIGHT+10),f'D01  双岩沢  T076-121　／　{label}',font=small,fill='#263f36')
            draw.text((WIDTH+17,HEADER+HEIGHT+10),f'固定の注視点　横位置 {distance:+.2f} m　　{index/FPS:.2f} 秒',font=small,fill='#263f36')
            video.stdin.write(frame_pair.tobytes())
            if frame in (0, PER_SHOT//2, PER_SHOT-1):
                terrain_checks[str(index)] = {'seconds':index/FPS,'printed_view':key,
                    'eye_m':eye.tolist(),'aim_m':source['target'],'offset_m':distance,
                    'fov_degrees':source['hfov']}
        ridge.W, ridge.H = WIDTH, HEIGHT
        try:
            shots = ((index, item[-1]) for index,item in enumerate(positions))
            ridge.main(terrain, plants, observe=pair, shots=shots)
        finally:
            video.stdin.close()
        if video.wait():
            raise RuntimeError('ffmpeg failed to write the comparison movie')
    (output.parent/'motion-cameras.json').write_text(json.dumps({
        'scene':'D01 T076-121 ridge-revision.json / ridge.py','fps':FPS,
        'frames':len(positions),'duration_seconds':len(positions)/FPS,
        'eye_height_m':1.62,'shot_centre_and_endpoints':terrain_checks
    }, ensure_ascii=False,indent=2)+'\n')


if __name__ == '__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('terrain',type=Path)
    parser.add_argument('plants',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    main(args.terrain,args.plants,args.output)
