"""Render the original washing shelf, alder and grass C at their world coordinates."""
from pathlib import Path
import base64, io, json, subprocess, sys
from zipfile import ZipFile
import numpy as np
from PIL import Image
from shore_inputs import HERE, DESIGN

REPO=DESIGN.parents[1]; FUT=REPO/'docs/progress/09.1-01/futaiwa/terrain'
GRASS=REPO/'docs/progress/09.1-02/futaiwa/meadow/plants'
def render(work,accepted,plants):
    work.mkdir(exist_ok=True,parents=True)
    sys.path.insert(0,str(HERE.parent/'d01-ridge-shore'))
    import ridge
    basin=ridge.BASIN
    atlas=ridge.colors(plants)
    with ZipFile(DESIGN/'phase-02-tree-source.zip') as z:
        ranges=json.loads(z.read('specimens/ranges-triangles.json'))
        (work/'foliage.py').write_bytes(z.read('revise_foliage.py'))
    from sky import sky, sun_vector
    yy,xx=np.mgrid[:512,:1024];az=((xx+.5)/1024-.5)*2*np.pi;el=(.5-(yy+.5)/512)*np.pi
    dirs=np.stack([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)],axis=-1).astype('f')
    sky_rgb,_=sky(dirs,.23,2.,0);np.uint8(np.clip(sky_rgb,0,255)).tofile(work/'sky.rgb')
    foliage=ridge.import_at('riparian_foliage',work/'foliage.py')
    context=[]
    for layer in ['floor','herbs','shrubs','wood','leaves','grass','flowers']:
        data=ridge.backdrop(np.load(accepted/(layer+'.npy'),mmap_mode='r'),layer,ranges,foliage)
        world=data[:,:,:3]+ridge.O
        bounds=world[:,0]
        sel=(bounds[:,0]>25)&(bounds[:,0]<74)&(bounds[:,2]>60)&(bounds[:,2]<122)
        context.append((world[sel],data[sel,:,6:8]*256,data[sel,0,8].astype(int)))
    def draw(label):
        triangles=[];textures=[]
        def addtex(arr):
            idx=len(textures);textures.append(np.asarray(arr,dtype='B'));return idx
        def add(v,uv,tid):
            if not len(v):return
            v=np.asarray(v).reshape(-1,3,3);uv=np.asarray(uv).reshape(-1,3,2)
            last=np.broadcast_to(np.asarray(tid).reshape(-1,1,1),(len(v),3,1))
            triangles.append(np.concatenate((v,uv,last),axis=-1).astype('f'))
        def model(path,origin):
            m=json.loads(path.read_text());ts=[]
            for e in m['textures']:
                ts.append(addtex(Image.open(io.BytesIO(base64.b64decode(e['source'].split(',')[1]))).convert('RGBA')))
            for e in m['elements']:
                for f in e['faces'].values():
                    names=f['vertices']
                    for j in range(1,len(names)-1):
                        tri=[names[0],names[j],names[j+1]]
                        add(np.asarray([e['vertices'][k] for k in tri])/16+origin,[f['uv'][k] for k in tri],ts[f['texture']])
        # Add the original world first. The edited native 12 x 12 m patch replaces
        # precisely those cells, including their real side faces. Water vertices keep their own Y.
        tids=[addtex(a) for a in atlas];water=addtex(np.array([[[42,115,125,120]]],'B'))
        watertri=[];wv=[];mids=[]
        for z in range(128):
            for x in range(112):
                a,b,c,d=basin['corners'][z,x]
                if x and not(57<=x<=69 and 80<=z<=92):
                    _,u,_,v=basin['corners'][z,x-1]
                    if a!=u or c!=v:
                        wv.extend([[(x,a,z),(x,c,z+1),(x,v,z+1)],[(x,a,z),(x,v,z+1),(x,u,z)]]);mids.extend([tids[5]]*2)
                if z and not(57<=x<=69 and 80<=z<=92):
                    _,_,u,v=basin['corners'][z-1,x]
                    if a!=u or b!=v:
                        wv.extend([[(x,a,z),(x+1,b,z),(x+1,v,z)],[(x,a,z),(x+1,v,z),(x,u,z)]]);mids.extend([tids[5]]*2)
                verts=[(x,a,z),(x+1,b,z),(x,c,z+1),(x+1,d,z+1)]
                for ii in ((0,1,3),(0,3,2)):
                    if not(57<=x<69 and 80<=z<92):
                        wv.append([verts[i] for i in ii]);mids.append(tids[min(7,basin['material'][z,x])])
                    if basin['water_kind'][z,x]:
                        w=basin['water'][z:z+2,x:x+2].ravel()
                        if np.isfinite(w).all():watertri.append([(verts[i][0],w[i],verts[i][2]) for i in ii])
        verts=np.asarray(wv);add(verts,verts[:,:,[0,2]]*16,mids)
        native=DESIGN/'review-sources'
        model(native/'terrain-revision'/('bank-before.bbmodel' if label=='before' else 'bank.bbmodel'),np.array([57,65,80]))
        model(native/'tree-revision/T061-094.bbmodel',np.array([61.5,64.78125,94.5]))
        for v,uv,tid in context:add(v,uv,np.asarray(tids)[tid])
        specimens=json.loads((native/'tree-revision/specimens.json').read_text())
        for entry in specimens:
            if entry['id']!='T061-094':
                model(native/'tree-revision'/(entry['id']+'.bbmodel'),np.asarray(entry['origin_m']))
        v=np.asarray(watertri);add(v,v[:,:,[0,2]]*16,water)
        allv=np.concatenate(triangles)
        with (work/'scene.bin').open('wb') as out:
            np.array([len(textures),len(allv),water],np.int32).tofile(out)
            for tex in textures:
                np.array([tex.shape[1],tex.shape[0]],'i').tofile(out);tex.tofile(out)
            allv.tofile(out)
        subprocess.run([work/'river',work/'scene.bin',work/'river.ppm',work/'sky.rgb'],check=True)
        Image.open(work/'river.ppm').save(HERE/f'river-{label}.jpg',quality=88,optimize=True)
    subprocess.run(['g++','-O3','-std=c++17',HERE/'river.cpp','-o',work/'river'],check=True)
    for label in ('before','after'):draw(label)
if __name__=='__main__':render(*map(Path,sys.argv[1:4]))
