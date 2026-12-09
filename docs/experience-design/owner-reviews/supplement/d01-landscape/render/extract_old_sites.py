"""Extract only archived terrestrial meshes, with source domains and rigid transforms."""
from pathlib import Path
from zipfile import ZipFile
import hashlib
import json
import subprocess
import tempfile
import numpy as np

HERE=Path(__file__).resolve().parent
DESIGN=HERE.parents[3]
EXPORT=r'''
int main(int argc,char**argv){
 MODE
 FILE*fp=fopen(argv[1],"wb");
 for(const auto&t:tri){
  float v[]={float(t.a.x),float(t.a.y),float(t.a.z),float(t.b.x),float(t.b.y),float(t.b.z),float(t.c.x),float(t.c.y),float(t.c.z),float(t.m)};
  fwrite(v,sizeof(float),10,fp);
 }
 fclose(fp);
}
'''
def run():
    checks={}
    with tempfile.TemporaryDirectory() as directory:
        tmp=Path(directory)
        for scenario,archive,folder,source,mode,translation,rotation in [
          ('estuary','phase-02-nature-source.zip','natural-environment/','nature.cpp','land=Inlet;terrain();',[62.9,60,94.4],[[-1,0,0],[0,1,0],[0,0,-1]]),
          ('coast-sand','phase-02-wave-source.zip','source/','terrain.hpp','newland=true;rockscene=false;beachMesh();',[39,60,76],[[0,0,-1],[0,1,0],[1,0,0]]),
          ('coast-rock','phase-02-wave-source.zip','source/','terrain.hpp','newland=true;rockscene=true;rockMesh();',[94,60,54],[[0,0,-1],[0,1,0],[1,0,0]])
        ]:
            archivepath=DESIGN/archive
            contents={}
            with ZipFile(archivepath) as zipped:
                names=[folder+source,folder+'textures.h',folder+'cutouts.h',folder+'grasscolor.h']
                if scenario=='estuary':names.append(folder+'raster-base.hpp')
                for name in names:
                    data=zipped.read(name)
                    contents[name]=hashlib.sha256(data).hexdigest()
                    (tmp/Path(name).name).write_bytes(data)
            original=(tmp/source).read_text()
            # Keep all terrain routines verbatim and replace only the program entry.
            original=original.replace('int main(', 'int archived_main(')
            (tmp/'export.cpp').write_text(original+'\n'+EXPORT.replace('MODE',mode))
            subprocess.run(['c++','-O2','-std=c++17',str(tmp/'export.cpp'),'-o',str(tmp/'export')],check=True,stdout=subprocess.DEVNULL)
            subprocess.run([str(tmp/'export'),str(tmp/'mesh.raw')],check=True)
            raw=np.fromfile(tmp/'mesh.raw',dtype='f4').reshape(-1,10)
            xyz=raw[:,:9].reshape(-1,3,3)
            source_extent=[xyz.reshape(-1,3).min(0).tolist(),xyz.reshape(-1,3).max(0).tolist()]
            xyz=xyz@np.array(rotation).T+translation
            mapping={0:'sand',1:'grass',2:'earth',3:'rock',4:'rock',5:'turf',9:'gravel'}
            material=np.array([mapping.get(int(m),'rock') for m in raw[:,9]],dtype='<U8')
            destination=HERE/f'archived-{scenario}.npz'
            np.savez_compressed(destination,xyz=xyz.astype('f4'),material=material)
            checks[scenario]={'archive':archive,'archive_sha256':hashlib.sha256(archivepath.read_bytes()).hexdigest(),
              'members_sha256':contents,'routine':mode,'source_extent_xyz_m':source_extent,'translation_m':translation,
              'rotation_matrix':rotation,'scale':1,'triangles':len(xyz),'world_extent_xyz_m':[xyz.reshape(-1,3).min(0).tolist(),xyz.reshape(-1,3).max(0).tolist()],
              'geometry_sha256':hashlib.sha256(xyz.astype('f4')).hexdigest(),
              'status':'terrain-only source-domain comparison','dynamic_water_included':False}
    (HERE/'archived-site-provenance.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':run()
