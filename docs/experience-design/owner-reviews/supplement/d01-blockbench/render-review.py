"""Offline review of the saved .bbmodel geometry. This is not a game renderer.

Coordinates, textures and cutouts come from the editable source. No beauty-only
geometry, normal smoothing, depth of field, fog, or per-shot scene substitutions.
"""
from pathlib import Path
from io import BytesIO
import argparse, base64, ctypes, hashlib, importlib.util, json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE=Path(__file__).resolve().parent
REPO=HERE.parents[4]
OLD=HERE.parent/'d01-landscape'
SCRATCH=Path(os.environ.get('D01_REVIEW_WORK',str(REPO/'build/d01-blockbench-review')))
SCRATCH.mkdir(parents=True,exist_ok=True)
OUT=HERE/'figures'
OUT.mkdir(exist_ok=True)

def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def unit(a):
    a=np.asarray(a,float);return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-12)
def save(path,value):
    Path(path).write_text(json.dumps(value,ensure_ascii=False,indent=2,default=lambda x:x.tolist() if hasattr(x,'tolist') else str(x))+'\n')

class Review:
    def __init__(self):
        self.tiles=[];self.tile_paths={};self.inputs={};self.arrays={}
        src=HERE/'raster.cpp';lib=SCRATCH/('d01-review-'+sha(src)[:16]+'.so')
        if not lib.exists():subprocess.run(['c++','-O3','-std=c++17','-shared','-fPIC',str(src),'-o',str(lib)],check=True)
        self.draw=ctypes.CDLL(str(lib)).draw
        p=ctypes.c_void_p
        self.draw.argtypes=[p,ctypes.c_int,p,ctypes.c_int,ctypes.c_int,p,p,p,p,ctypes.c_int,p]
        self.plain=np.full((256,256,4),255,'u1');self.plain[:,:,:3]=[99,145,158]
        self.water_id=self.tile('unchanged-D02-water-reference',self.plain)

    def tile(self,key,pixels):
        if key in self.tile_paths:return self.tile_paths[key]
        a=np.asarray(pixels,dtype='u1');h,w=a.shape[:2]
        if 256%h or 256%w:raise ValueError('Texture must have native dimensions dividing 256: '+key)
        a=np.tile(a,(256//h,256//w,1))
        i=len(self.tiles);self.tiles.append(a);self.tile_paths[key]=i
        return i

    def model(self,path,offset=(0,0,0),yaw=0,exclude=()):
        path=Path(path).resolve();d=json.loads(path.read_text());self.inputs[str(path.relative_to(REPO))]=sha(path)
        mapping={};texture_size={}
        for i,t in enumerate(d.get('textures',[])):
            if str(t.get('source','')).startswith('data:'):
                raw=base64.b64decode(t['source'].split(',',1)[1]);im=Image.open(BytesIO(raw)).convert('RGBA')
                key='embedded:'+hashlib.sha256(raw).hexdigest()
            else:
                rel=t.get('relative_path') or t.get('path') or t['name']
                f=(path.parent/rel).resolve()
                if not f.is_file():raise FileNotFoundError(f)
                im=Image.open(f).convert('RGBA');key='file:'+sha(f)
                self.inputs[str(f.relative_to(REPO))]=sha(f)
            mapping[i]=mapping[t.get('uuid',str(i))]=self.tile(key,np.asarray(im))
            texture_size[i]=(float(t.get('uv_width',im.width)),float(t.get('uv_height',im.height)),im.width,im.height)
            texture_size[t.get('uuid',str(i))]=texture_size[i]
        root=np.asarray(d.get('unhandled_root_fields',{}).get('world_origin_m',[0,0,0]),float)
        theta=math.radians(yaw);rot=np.array([[math.cos(theta),0,math.sin(theta)],[0,1,0],[-math.sin(theta),0,math.cos(theta)]])
        chunks=[]
        for e in d['elements']:
            if not e.get('visibility',True) or any(s in e['name'] for s in exclude):continue
            if e.get('type')!='mesh':raise ValueError('Unregistered element type in '+str(path))
            if any(abs(x)>1e-8 for x in e.get('rotation',[0,0,0])):raise ValueError('Nonzero element rotation must be baked explicitly')
            for f in e['faces'].values():
                tx=f.get('texture')
                if tx is None or tx is False:continue
                ids=f['vertices'];v=np.array([e['vertices'][k] for k in ids],float)/16+root
                v=v@rot.T+np.asarray(offset)
                uv=np.array([f['uv'][k] for k in ids],float)
                uw,uh,pw,ph=texture_size[tx]
                uv*=np.array([pw/uw,ph/uh])/256
                n=unit(np.cross(v[1]-v[0],v[-1]-v[0]))
                a=np.zeros((len(v),15),'f4');a[:,:3]=v;a[:,3:6]=n;a[:,6:8]=uv;a[:,8]=mapping[tx];a[:,9:12]=1
                for k in range(1,len(v)-1):chunks.append(a[[0,k,k+1]])
        if not chunks:return np.empty((0,3,15),'f4')
        return np.ascontiguousarray(chunks,dtype='f4')

    def inherited_plants(self):
        atlas=np.load(SCRATCH/'adopted-meadow/plant-rgba.npy')
        mapping={205+i:self.tile('accepted-C/'+str(i),im) for i,im in enumerate(atlas)}
        out=[]
        for name in ['grass','flowers']:
            p=SCRATCH/'adopted-meadow'/f'{name}.npy'
            a=np.load(p).reshape(-1,3,15).copy()
            a[:,:,6:8]/=4
            labels=np.rint(a[:,0,8]).astype(int)
            for old,new in mapping.items():a[labels==old,:,8]=new
            a[:,:,9:12]=1;a[:,:,12:]=0
            out.append(a)
            self.inputs['accepted-C/'+name]=sha(p)
        return np.concatenate(out)

    def old47(self,site):
        folder=SCRATCH/'old47-scenes'
        a=np.load(folder/(site+'.npy')).copy()
        atlas=np.load(folder/(site+'-atlas.npy'))
        used=np.unique(a[:,:,8].astype(int));remap={int(k):self.tile('old47/'+site+'/'+str(k),atlas[k]) for k in used}
        labels=np.rint(a[:,0,8]).astype(int)
        for old,new in remap.items():a[labels==old,:,8]=new
        # Face normals are recomputed for both sides of a controlled comparison.
        a[:,:,3:6]=unit(np.cross(a[:,1,:3]-a[:,0,:3],a[:,2,:3]-a[:,0,:3]))[:,None]
        a[:,:,12:]=0
        self.inputs['history47/'+site]=sha(folder/(site+'.npy'))
        return a

    def water(self,site):
        if site=='volcano':return np.empty((0,3,15),'f4')
        z,x=np.mgrid[:128,:112].astype(float)
        if site=='futaiwa':
            data=np.load(REPO/'docs/progress/09.1-01/futaiwa/terrain/basin.npz')
            wet=data['water_kind']>0;h=data['water'];hs=np.stack([h[:-1,:-1],h[:-1,1:],h[1:,:-1],h[1:,1:]],-1)
        else:wet=np.ones(x.shape,bool);hs=np.full((*x.shape,4),60.)
        p=np.stack([np.stack([x,hs[:,:,0],z],-1),np.stack([x+1,hs[:,:,1],z],-1),np.stack([x,hs[:,:,2],z+1],-1),np.stack([x+1,hs[:,:,3],z+1],-1)],2)[wet]
        p=p[:,[[0,3,1],[0,2,3]]].reshape(-1,3,3);p=p[np.isfinite(p).all((1,2))]
        a=np.zeros((len(p),3,15),'f4');a[:,:,:3]=p;a[:,:,4]=1;a[:,:,8]=self.water_id;a[:,:,9:12]=1
        return a

    def image(self,a,eye,target,fov=70,width=1440,height=810,mode='textured',ortho=None):
        a=np.ascontiguousarray(a,dtype='f4');fw=unit(np.asarray(target)-eye);right=unit(np.cross([0,1,0],fw));up=np.cross(fw,right)
        cam=np.r_[eye,right,up,fw,width/(2*np.tan(np.deg2rad(fov/2))),0 if ortho is None else width/ortho].astype('f8')
        rgb=np.empty((height,width,3),'u1');rgb[:]=[197,214,223] if mode!='clay' else [223,229,231]
        depth=np.zeros((height,width),'f4');ids=np.full((height,width),-1,'i2')
        atlas=np.ascontiguousarray(self.tiles,dtype='u1')
        self.draw(a.ctypes.data,a.size//15,atlas.ctypes.data,width,height,cam.ctypes.data,depth.ctypes.data,ids.ctypes.data,rgb.ctypes.data,int(mode=='clay'),None)
        meta={'eye_m':list(eye),'target_m':list(target),'horizontal_fov_degrees':fov,'orthographic_width_m':ortho,'dimensions_px':[width,height],
          'mode':mode,'triangles':len(a),'geometry_and_uv_buffer_sha256':hashlib.sha256(a).hexdigest(),
          'all_modes_same_flat_normals':True,'fog':False,'depth_of_field':False,'cast_shadow':False,'tone_mapping':False,
          'light_direction':[-.31,.79,-.41],'ambient':.59,'directional':.46,'source_files':dict(self.inputs),
          'renderer':'offline exact-source rasterizer; NOT a Blockbench screenshot or Minecraft capture'}
        return Image.fromarray(rgb),meta

    def shot(self,a,name,eye,target,**kwargs):
        im,meta=self.image(a,eye,target,**kwargs)
        path=OUT/(name+'.jpg');im.save(path,quality=94,subsampling=0)
        meta['image_sha256']=sha(path);meta['image']=path.name
        save(OUT/(name+'.json'),meta)
        print(name,len(a),flush=True)
        return im,meta

def main():
    p=argparse.ArgumentParser();p.add_argument('--specimen');p.add_argument('--name',default='specimen-test');p.add_argument('--clay',action='store_true');p.add_argument('--no-leaves',action='store_true');args=p.parse_args()
    review=Review()
    if args.specimen:
        a=review.model(Path(args.specimen),exclude=('leaf',) if args.no_leaves else ())
        low=a[:,:,:3].min((0,1));high=a[:,:,:3].max((0,1));center=(low+high)/2;r=float(max(high-low))
        eye=center+np.array([1.05,.18,1.50])*r
        review.shot(a,args.name,eye,center,fov=40,width=1100,height=1100,mode='clay' if args.clay else 'textured')

if __name__=='__main__':main()
