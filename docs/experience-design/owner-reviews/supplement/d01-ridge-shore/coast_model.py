"""Export the same specimen 127 used in the wave scene, in metres and Blockbench units."""
import base64
import io
import json
import re
import subprocess
import tempfile
import uuid
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from PIL import Image
from coast_scene import DESIGN, HERE

def uid(label):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, 'liferp/coast-127/r2/'+label))

def asset_array(z,name,shape):
    data = z.read('source/'+name).decode().split('=',1)[1]
    import ast
    values=ast.literal_eval(data.split(';',1)[0].strip().replace('{','[').replace('}',']'))
    if len(shape)==2:return np.array(values,'u1').reshape(shape)
    table=np.zeros(shape,'u1')
    for i,row in enumerate(values):table[i,:len(row),:]=row
    return table

def textures():
    with ZipFile(DESIGN/'phase-02-wave-source.zip') as z:
        values=asset_array(z,'textures.h',(11,32,256))
        cut=asset_array(z,'cutouts.h',(4,256))[0].reshape(16,16)
    sheets=[]
    for idx,paint in [(6,[104,78,54]),(7,[78,117,79])]:
        tile=np.zeros((16,16,4),'u1');tile[:,:,:3]=np.array(paint)*(1+.65*(values[idx,0].reshape(16,16).astype(float)/128-1))[:,:,None]
        tile[:,:,3]=cut if idx==7 else 255
        sheets.append(np.tile(tile,(16,16,1)))
    return sheets

def export_model(tris,sheets):
    origin=np.array([-4.8,tris[:10,:9].reshape(-1,3)[:,1].min()+.125,10.])
    # The ground at the centre comes from the archived profile, not the tilted trunk corner.
    bend=.85*(np.sin(10*.23)-np.sin(9*.23))+1.2*(np.sin(10*.063)-np.sin(9*.063))+4*np.exp(-((10-37)/9)**2)-4*np.exp(-((9-37)/9)**2)
    height=np.interp(-4.8-bend,[-17,-9,-5,-2.5,0,2,4,5,8,11,14,21,28],[2.75,2.5,1.75,1.25,.875,.50,.125,0,-.50,-1.125,-1.75,-3,-4.5])+.8/6*(.55*np.sin(1.5)*np.sin(.09)+.35*(1-np.cos(.28)))
    origin[1]=height
    model={'meta':{'format_version':'5.0','model_format':'free','box_uv':False},'name':'海岸の風衝木 127','resolution':{'width':256,'height':256},'elements':[],'outliner':[],'textures':[]}
    for i,tex in enumerate(sheets):
        mem=io.BytesIO();Image.fromarray(tex).save(mem,format='PNG',optimize=True)
        model['textures'].append({'id':str(i),'uuid':uid('tex'+str(i)),'name':['coast-bark','coast-spray'][i]+'.png','width':256,'height':256,'uv_width':256,'uv_height':256,'mode':'bitmap','wrap_mode':'repeat','internal':True,'source':'data:image/png;base64,'+base64.b64encode(mem.getvalue()).decode()})
    for i,tag in enumerate(['根・幹・枝','透過の葉']):
        batch=tris[tris[:,-1]==6+i,:9].reshape(-1,3,3)
        el={'name':tag,'type':'mesh','origin':[0,0,0],'rotation':[0,0,0],'uuid':uid(tag),'vertices':{},'faces':{}};vmap={}
        for j,pts in enumerate(batch):
            normal=np.cross(pts[1]-pts[0],pts[2]-pts[0]);normal=normal/np.linalg.norm(normal)
            vertical=np.array([0.,1.,0.]);u=np.cross(vertical,normal)
            if np.linalg.norm(u)<.001:u=np.array([1.,0.,0.])
            u/=np.linalg.norm(u);v=np.cross(normal,u)
            uv=np.stack([pts@u,pts@v],axis=1)*16
            uv-=np.floor(uv.min(axis=0)/16)*16
            ids=[]
            for pt in pts:
                tup=tuple(pt);key=vmap.setdefault(tup,format(len(vmap),'x'));ids.append(key)
                el['vertices'][key]=np.round((pt-origin)*16,6).tolist()
            el['faces'][format(j,'x')]={'vertices':ids,'uv':{k:v.round(5).tolist() for k,v in zip(ids,uv)},'texture':i}
        model['elements'].append(el); model['outliner'].append(el['uuid'])
    (HERE/'coast127.bbmodel').write_text(json.dumps(model,ensure_ascii=False,separators=(',',':'))+'\n')
    return origin
def main():
    with tempfile.TemporaryDirectory() as td,ZipFile(DESIGN/'phase-02-tree-source.zip') as z:
        t=Path(td)
        (t/'coast127.cpp').write_bytes(z.read('coast127.cpp'))
        (t/'coastal_sprays.h').write_bytes((HERE/'coastal_sprays_v2.h').read_bytes())
        subprocess.run(['c++','-std=c++17','-O2',str(t/'coast127.cpp'),'-o',str(t/'spec')],check=True)
        subprocess.run([str(t/'spec'),str(t/'spec.f32')],check=True)
        tri=np.fromfile(t/'spec.f32','f4').reshape(-1,10)
        old=np.load(io.BytesIO(z.read('specimens/coast127.npz')))['triangles']
    def toset(a):return set(tuple(v) for v in a[a[:,-1]==6])
    common=toset(old)&toset(tri)
    assert len(common)==(2+3+6)*10  # trunk, three roots and six primary limbs, including caps
    origin=export_model(tri,textures())
    (HERE/'coast127-check.json').write_text(json.dumps({'world_origin_m':origin.tolist(),'same_primary_timber_triangles':len(common),'previous_triangles':len(old),'candidate_triangles':len(tri),'unit':'metre, Blockbench 16 units per metre'},indent=2)+'\n')
if __name__=='__main__':main()
