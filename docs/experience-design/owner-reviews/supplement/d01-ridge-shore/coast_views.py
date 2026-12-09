from pathlib import Path
import subprocess
import tempfile
from zipfile import ZipFile
from PIL import Image
from coast_scene import land_header,HERE,DESIGN

def main():
    with tempfile.TemporaryDirectory() as td, ZipFile(DESIGN/'phase-02-wave-source.zip') as z:
        tmp=Path(td)
        for name in ['textures.h','cutouts.h','grasscolor.h']:
            (tmp/name).write_bytes(z.read('source/'+name))
        for revision,label in [(False,'before'),(True,'after')]:
            (tmp/'terrain.hpp').write_text(land_header(z.read('source/terrain.hpp').decode(),revision))
            subprocess.run(['c++','-O2','-std=c++17','-I',str(tmp),str(HERE/'coast_views.cpp'),'-o',str(tmp/'view')],check=True)
            for view in ('eye','under'):
                subprocess.run([str(tmp/'view'),view,str(tmp/'view.ppm')],check=True)
                Image.open(tmp/'view.ppm').save(HERE/f'coast-{view}-{label}.jpg',quality=94,subsampling=0)
if __name__=='__main__':main()
