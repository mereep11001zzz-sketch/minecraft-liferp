"""Stage selected native sources in a temporary build directory for the design review."""
from pathlib import Path
import importlib.util
import os
import subprocess
import sys
import numpy as np
from zipfile import ZipFile
from PIL import Image

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parents[2]
D01 = HERE.parent / 'd01-ridge-shore'

def native_scene(folder, revised):
    folder.mkdir(parents=True, exist_ok=True)
    spec = importlib.util.spec_from_file_location('coast_scene', D01 / 'coast_scene.py')
    land = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(land)
    with ZipFile(DESIGN / 'phase-02-wave-source.zip') as archive:
        for name in ['textures.h', 'cutouts.h', 'grasscolor.h', 'terrain.hpp', 'sea.cpp']:
            source = archive.read('source/' + name).decode()
            if name == 'terrain.hpp':
                source = land.land_header(source, revised)
            (folder/name).write_text(source)
    subprocess.run(['patch','--silent','-p0','-i',HERE.parent/'d02-wave'/'wave.patch'], cwd=folder,check=True)

def match_sky(folder):
    from sky import sky, cloud_shadow, sun_vector, palettes
    phase=.23
    z,x=np.mgrid[:512,:1024];az=((x+.5)/1024-.5)*2*np.pi;el=(.5-(z+.5)/512)*np.pi
    r=np.stack([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)],axis=-1).astype('f')
    pixels,_=sky(r,phase,2.,0)
    np.uint8(np.clip(pixels,0,255)).tofile(folder/'sky.rgb')
    z,x=np.mgrid[:256,:256];pos=np.stack([x/2.-40,np.zeros_like(x),z/2.-28],axis=-1)
    np.uint8(255*cloud_shadow(pos,phase,2.,0)).tofile(folder/'light.gray')
    h=(folder/'terrain.hpp').read_text()
    a=h.index('V sun=unit(');b=h.index('struct Pixel',a)
    sunlight=','.join(str(float(v)) for v in sun_vector(phase))
    h=h[:a]+'V sun=unit({'+sunlight+'}),skyNear{166,206,223},skyTop{83,155,205};\n#include "env_sample.h"\n'+h[b:]
    h=h.replace('(.74+.31*max(0.,dot(n,sun)))*(sh.i>=0?.76:1.)','(.65+.44*max(0.,dot(n,sun))*groundCloud(p)*(sh.i>=0?.27:1.))')
    (folder/'terrain.hpp').write_text(h)
    (folder/'env_sample.h').write_bytes((HERE/'env_sample.h').read_bytes())

def stills(work):
    for label in ('before','after','optical-base'):
        folder=work/label
        native_scene(folder,label!='before')
        match_sky(folder)
        src=(folder/'sea.cpp').read_text()
        src=src.replace('int main(int argc,char**argv){','int main(int argc,char**argv){readEnvironment();')
        src=src.replace('if(view=="shore"){','if(view=="bank"){eye={8.0,1.0,2.5};forward=unit({-.57,.035,1.});fov=56.;}\n else if(view=="shore"){')
        if label!='optical-base':
            anchor='double ramp=cl(.50+.79*n.x+.24*n.z);'
            src=src.replace(anchor,'V reflect=unit(q.dir-n*(2*dot(q.dir,n)));reflected=sky(reflect);\n '+anchor)
            anchor='double trans=cl(exp(-depth*'
            src=src.replace(anchor,'double shine=pow(max(0.,dot(reflect,sun)),130)*groundCloud(p); c=c+V{135,122,77}*shine;\n '+anchor)
        (folder/'sea.cpp').write_text(src)
        subprocess.run(['g++','-O3','-fopenmp','-std=c++17','sea.cpp','-o','sea'],cwd=folder,check=True)
        for site in ('sand','rock'):
            views=[('bank','hit 1 3.45 0 0\nback 1 5.60 0 0\n'),('return','exit 1 5.60 0 0\n'),('closer','offshore 1 0 0 0\nshoal 1 2.60 0 0\nstrike 1 3.45 0 0\nretreat 1 5.60 0 0\n')]
            if label=='before': views=[('bank','back 1 5.60 0 0\n')]
            if label=='optical-base': views=[('bank','back 1 5.60 0 0\n')]
            for view,schedule in views:
                (folder/'times').write_text(schedule)
                subprocess.run([folder/'sea',site,view,'780','440',str(folder/site),folder/'times'],cwd=folder,env={**os.environ,'OMP_NUM_THREADS':'3'},check=True)
                for row in schedule.splitlines():
                    name=row.split()[0]
                    file=site+'-'+(label if name=='back' else name)+'.jpg'
                    Image.open(folder/(site+name+'.ppm')).save(HERE/file,quality=86,optimize=True)

if __name__=='__main__':
    stills(Path(sys.argv[1]).resolve())
