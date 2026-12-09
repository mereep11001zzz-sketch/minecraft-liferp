"""Make matched shore contact sheets, retaining the legacy frames when supplied."""
from pathlib import Path
import argparse, os, shutil, subprocess, tempfile, zipfile
from PIL import Image, ImageDraw
from owner_figures import canvas, t, ink, muted, green, font, ROOT, DEST
TIMES=[('offshore',0.0,'沖のうねり'),('normal',2.60,'浅瀬の波頭'),('strike',3.45,'砕波'),('back',5.60,'引き波')]
def build(archive,cached):
    with tempfile.TemporaryDirectory() as tmp:
        stage=Path(tmp); src=stage/'source';src.mkdir()
        with zipfile.ZipFile(archive) as z:
            for n in ['sea.cpp','terrain.hpp','cutouts.h','textures.h','grasscolor.h']:
                (src/n).write_bytes(z.read('source/'+n))
        subprocess.run(['g++','-O3','-std=c++17','-fopenmp',str(src/'sea.cpp'),'-o',str(stage/'sea')],check=True)
        def frame(coast,name):
            f=cached/(coast+'-closer-'+name+'.png') if cached else None
            if f and f.exists(): return Image.open(f).convert('RGB')
            return Image.open(stage/(coast+'-'+name+'.ppm')).convert('RGB')
        for coast in ['sand','rock']:
            plan=stage/(coast+'.txt')
            plan.write_text(''.join(f'{name} 1 {sec} 0 0\n' for name,sec,_ in TIMES if not cached or not (cached/(coast+'-closer-'+name+'.png')).exists()))
            if plan.stat().st_size:
                subprocess.run([str(stage/'sea'),coast,'closer','1040','576',str(stage/(coast+'-')),str(plan)],check=True,env={**os.environ,'OMP_NUM_THREADS':'3'})
        for k in (0,2):
            im=Image.new('RGB',(1900,1200),'#eeefe5');d=ImageDraw.Draw(im)
            for j,(name,sec,desc) in enumerate(TIMES[k:k+2]):
                xx=100+j*894
                t(d,(xx,8),f'{sec:.2f} s　{desc}',36,ink,True)
                for i,coast in enumerate(['sand','rock']):
                    yy=75+525*i
                    tile=frame(coast,name);tile.thumbnail((875,485))
                    im.paste(tile,(xx,yy))
                    t(d,(xx+11,yy+7),'砂浜' if not i else '岩岸',26,'#263530',True)
            t(d,(102,1118),'潮位 0 m  ／  通常波  ／  沖波の周期 6 秒・波長 15 m  ／  同じカメラ・光・粒子ゼロ',31,muted)
            im.save(DEST/('d02-wave-'+str(1+k//2)+'.jpg'),quality=91,optimize=True,subsampling=0)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--archive',type=Path,default=ROOT.parent/'phase-02-wave-source.zip')
    parser.add_argument('--cached-plates',type=Path)
    args=parser.parse_args();build(args.archive,args.cached_plates)
