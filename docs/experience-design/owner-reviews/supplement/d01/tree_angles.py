"""Capture 4 native trees from two orientations with the archived foliage renderer."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import zipfile

import numpy as np
from PIL import Image, ImageDraw

from lateral import DARK, MUTED, OUT, PALE, caption, unit

TREES = OUT.parents[2] / 'review-sources/tree-revision'
SPECIMENS = [('T076-121', '尾根のマツ'), ('T061-094', '水辺のハンノキ'),
             ('T043-010','マツの若木'), ('R049-038','マツの実生')]
W, H = 379, 334


def load_saved_renderer(tmp):
    with zipfile.ZipFile(TREES / 'figure-source.zip') as archive:
        for name in ('render.py', 'raster.cpp'):
            (tmp / name).write_bytes(archive.read(name))
    subprocess.run(['c++','-std=c++17','-O3','-fPIC','-shared',str(tmp/'raster.cpp'),'-o',str(tmp/'raster.so')], check=True)
    # The archived reader prefixes native sheets with legacy materials. This shoot has
    # no legacy objects or ground: an empty prefix leaves the original pair untouched.
    np.save(tmp/'empty-prefix.npy', np.empty((0,64,64,4), np.uint8))
    os.environ.update(TREE_MODELS=str(TREES), TREE_ATLAS=str(tmp/'empty-prefix.npy'))
    spec = importlib.util.spec_from_file_location('native_tree_render', tmp/'render.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def camera_fit(positions, direction):
    right = unit(np.cross([0,1,0], direction)); up = np.cross(direction, right)
    plane = np.column_stack((positions @ right, positions @ up))
    width, height = np.ptp(plane,axis=0)
    center_uv = (plane.min(0) + plane.max(0))/2
    center = center_uv[0]*right + center_uv[1]*up + np.mean(positions @ direction)*direction
    return center, min((W-40)/width,(H-26)/height)


def main():
    gap = 9; header = 113; rowsize = H+47
    board = Image.new('RGB',(4*(W+gap)+gap,header+2*rowsize+58),DARK)
    caption(board,(12,10),'葉の向きと枝間の抜け',34,PALE,True)
    caption(board,(13,58),'保存後の4原本を同じ方位から水平・仰角65°で観察。地盤を外し、葉の透過・表裏と木部を表示。',21,MUTED)
    views = [('水平 0°',np.array([0.,0.,1.])), ('下から 65°',unit(np.array([0.,np.sin(np.deg2rad(65)),np.cos(np.deg2rad(65))])))]
    output = {}
    with tempfile.TemporaryDirectory() as path:
        module = load_saved_renderer(Path(path))
        for i,(tree, title) in enumerate(SPECIMENS):
            polygons, atlas, _, _ = module.readmodel(tree)
            vertices = polygons[:,:,:3].reshape(-1,3)
            cameras = [camera_fit(vertices,direction) for _,direction in views]
            scale = min(v[1] for v in cameras)
            output[tree] = {}
            for j,((name,direction), (target,_)) in enumerate(zip(views,cameras)):
                eye = target - 1024*direction
                cam = module.makecam(eye,target,50,W,H); cam[13] = scale
                rgb = np.empty((H,W,3),np.uint8); rgb[:] = (219,230,228)
                depth = np.zeros((H,W),np.float32); mat = np.full((H,W),-1,np.int16)
                pts = np.ascontiguousarray(polygons, np.float32)
                module.lib(pts.ctypes.data,pts.size//15,atlas.ctypes.data,W,H,cam.ctypes.data,depth.ctypes.data,mat.ctypes.data,rgb.ctypes.data)
                nleaf = int((mat==1).sum()); assert nleaf > 0
                output[tree][str((0,65)[j])] = {'leaf_pixels_visible': nleaf,'wood_pixels_visible': int((mat==0).sum()),'pixels_per_m':round(scale,3)}
                x = gap + i*(W+gap); y = header+j*rowsize
                caption(board,(x,y-9),f'{title}　{tree}',19,PALE,True)
                board.paste(Image.fromarray(rgb),(x,y+19))
                label_width = 99 if j==0 else 125
                ImageDraw.Draw(board).rectangle((x+7,y+25,x+label_width,y+51),fill=DARK)
                caption(board,(x+12,y+28),name,17,PALE)
    caption(board,(12,header+2*rowsize+8),'上下は個体内で同縮尺。実生も枝先を読めるまで拡大しており、個体間の寸法比較は成長冊へ。改訂前後は尾根のマツの同視点対で比較。',18,MUTED)
    board.save(OUT/'tree-leaf-angles.jpg',quality=94,subsampling=0)
    (OUT/'tree-angle-check.json').write_text(json.dumps(output,indent=2)+'\n')


if __name__ == '__main__':
    main()
