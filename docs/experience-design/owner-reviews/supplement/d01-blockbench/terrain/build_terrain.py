"""D01 editable terrain design studies; metres in controls, 16 BB units/metre.

The accepted basin is read only. Its contact triangles are a named retained
substrate, not presented as a new landform. Proposed bodies are separate closed
meshes with individual geological/soil roles. No game code is generated.
"""
from pathlib import Path
from functools import lru_cache
import argparse, hashlib, json, math, uuid
import numpy as np
from scipy.ndimage import distance_transform_edt
from scipy.spatial import cKDTree

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[5]
SOURCE = REPO/'docs/progress/09.1-01/futaiwa/terrain'
ORIGIN = np.array([56.,60.,74.])
NAMES = ['stone','dirt','coarse_dirt','dirt_path_top','grass_block_top','sand','gravel','podzol_top','mud','clay','basalt_side','basalt_top','tuff','andesite','grass_soil_pocket','rock_soil_hard','path_trampling']
MATS = {v:i for i,v in enumerate(NAMES)}
NS = uuid.UUID('0a8b9d2c-fc04-4d8c-a238-b56f532e8e77')

def uid(s): return str(uuid.uuid5(NS,s))
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dump(p,v): Path(p).write_text(json.dumps(v,ensure_ascii=False,indent=2,default=lambda x:x.tolist() if hasattr(x,'tolist') else str(x))+'\n')
def unit(x):
    x=np.asarray(x,float);return x/max(1e-12,np.linalg.norm(x))

@lru_cache(None)
def basin(): return dict(np.load(SOURCE/'basin.npz'))
@lru_cache(None)
def route(): return np.genfromtxt(SOURCE/'route.csv',delimiter=',',names=True)
@lru_cache(None)
def anchors():
    d=json.loads((HERE/'protected-anchors.json').read_text())
    return d,np.asarray(d['grass_xz_m']+d['flowers_xz_m'])

def accepted_height(x,z):
    """Exact two-triangle interpolation of NW,NE,SW,SE basin.corners."""
    x,z=np.broadcast_arrays(np.asarray(x,float),np.asarray(z,float))
    ix=np.clip(np.floor(x).astype(int),0,111);iz=np.clip(np.floor(z).astype(int),0,127)
    u=np.clip(x-ix,0,1);v=np.clip(z-iz,0,1);c=basin()['corners'][iz,ix]
    out=np.where(u>=v,c[...,0]*(1-u)+c[...,1]*(u-v)+c[...,3]*v,c[...,0]*(1-v)+c[...,2]*(v-u)+c[...,3]*u)
    return float(out) if out.ndim==0 else out

def signed_area(p):
    p=np.asarray(p,float)
    return .5*sum(p[i,0]*p[(i+1)%len(p),1]-p[(i+1)%len(p),0]*p[i,1] for i in range(len(p)))

def earclip(poly):
    """Triangulate one simple CCW XZ polygon without an artificial centre fan."""
    p=np.asarray(poly,float);ids=list(range(len(p)));out=[]
    def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def inside(q,a,b,c):return cross(a,b,q)>=-1e-9 and cross(b,c,q)>=-1e-9 and cross(c,a,q)>=-1e-9
    while len(ids)>3:
        cut=False
        for j in range(len(ids)):
            a,b,c=ids[j-1],ids[j],ids[(j+1)%len(ids)]
            if cross(p[a],p[b],p[c])<=1e-9:continue
            if any(inside(p[k],p[a],p[b],p[c]) for k in ids if k not in (a,b,c)):continue
            out.append((a,b,c));del ids[j];cut=True;break
        if not cut:raise ValueError('Non-simple/degenerate polygon '+str(poly))
    out.append(tuple(ids));return out

class Body:
    def __init__(self,name,role,closed=True,meta=None):
        self.name=name;self.role=role;self.closed=closed;self.vertices=[];self.faces=[];self.meta=meta or {};self._lookup={}
    def vertex(self,p):
        p=tuple(float(q) for q in p)
        if p not in self._lookup:self._lookup[p]=len(self.vertices);self.vertices.append(p)
        return self._lookup[p]
    def face(self,points,material,uv_center=None,across=None):
        p=np.asarray(points,float);n=unit(np.cross(p[1]-p[0],p[-1]-p[0]))
        if np.linalg.norm(n)<.5:return
        if across is not None:
            t=unit(np.asarray(across,float)-n*np.dot(across,n))
        elif abs(n[1])>.6:
            t=unit(np.array([1.,0,0])-n*n[0])
        else:
            t=unit(np.cross([0.,1,0],n))
        v=unit(np.cross(n,t));center=np.zeros(3) if uv_center is None else np.asarray(uv_center,float)
        uv=np.stack([(p-center)@t,(p-center)@v],-1)*16
        if uv_center is not None:uv+=128
        ids=[self.vertex(q) for q in p]
        self.faces.append((ids,uv,MATS[material]))
    def export(self,scene):
        return {'name':self.name,'type':'mesh','uuid':uid(scene+'/'+self.name),'origin':[0,0,0],'rotation':[0,0,0],
          'shading':'flat','export':True,'visibility':True,'locked':False,
          'vertices':{str(i):np.round((np.asarray(p)-ORIGIN)*16,8).tolist() for i,p in enumerate(self.vertices)},
          'faces':{str(i):{'vertices':[str(q) for q in ids],'uv':{str(q):np.round(uv[j],8).tolist() for j,q in enumerate(ids)},'texture':int(tx)} for i,(ids,uv,tx) in enumerate(self.faces)},
          'd01':{'role':self.role,'closed_body':self.closed,**self.meta}}

def prism(name,poly,top,base,material='stone',side=None,undercut=0.,role='proposed-offroute-rock-body'):
    """Closed polygonal geological/soil volume, with optional recessed waist.

    top: [Y at centroid, slope X, slope Z] or explicit ring heights.
    The waist is a real displaced ring, not an albedo crack or dark decal.
    """
    p=np.asarray(poly,float)
    if signed_area(p)<0:
        p=p[::-1]
        if len(top)!=3:top=list(reversed(top))
        if not np.isscalar(base):base=list(reversed(base))
    c=p.mean(0);n=len(p)
    if len(top)==3:y=top[0]+(p-c)@np.array(top[1:])
    else:y=np.asarray(top,float)
    if np.isscalar(base):bottom=np.full(n,float(base))
    else:bottom=np.asarray(base,float)
    if np.any(y-bottom<.05):raise ValueError('Non-positive body thickness '+name)
    top3=np.c_[p[:,0],y,p[:,1]];bot3=np.c_[p[:,0],bottom,p[:,1]]
    b=Body(name,role,True,{'top_material':material,'undercut_m':undercut})
    if undercut:
        # Recess only the camera-facing west side: a cut into the rock body.
        waist=p.copy();factor=np.clip((c[0]-p[:,0])/max(.1,np.ptp(p[:,0])/2),0,1)
        waist[:,0]+=undercut*factor
        waist3=np.c_[waist[:,0],y-np.minimum(1.4,(y-bottom)*.35),waist[:,1]]
        rings=[bot3,waist3,top3]
    else:rings=[bot3,top3]
    for lo,hi in zip(rings,rings[1:]):
        for i in range(n):
            j=(i+1)%n
            q=[lo[i],hi[i],hi[j],lo[j]]
            # Two planar triangles keep a sloping noncoplanar wall honest.
            b.face([q[0],q[1],q[2]],side or material);b.face([q[0],q[2],q[3]],side or material)
    for a,d,e in earclip(p):
        local_boundary=material in ('grass_soil_pocket','rock_soil_hard','path_trampling')
        b.face([top3[e],top3[d],top3[a]],material,[c[0],float(y.mean()),c[1]] if local_boundary else None,[1.,0,0] if local_boundary else None)
        b.face([bot3[a],bot3[d],bot3[e]],side or material)
    return b

def octagon(x0,z0,x1,z1,cut=.13):
    dx=(x1-x0)*cut;dz=(z1-z0)*cut
    return [[x0+dx,z0],[x1-dx,z0],[x1,z0+dz],[x1,z1-dz],[x1-dx,z1],[x0+dx,z1],[x0,z1-dz],[x0,z0+dz]]

def protected_aabb(body):
    """Conservative clearance: all active plant positions, route and J."""
    a=np.asarray(body.vertices);lo=a[:,[0,2]].min(0);hi=a[:,[0,2]].max(0);cfg,plants=anchors()
    pad=cfg['plant_clearance_m'];hits=((plants>=lo-pad)&(plants<=hi+pad)).all(1)
    r=route();q=np.c_[r['x'],r['z']];rp=cfg['route_clearance_m'];rhits=((q>=lo-rp)&(q<=hi+rp)).all(1)
    j=np.asarray(cfg['root_j']['center_xz_m']);rad=cfg['root_j']['radius_m'];jh=bool(((j>=lo-rad)&(j<=hi+rad)).all())
    wet=basin()['water_kind'];x0,x1=np.clip([math.floor(lo[0]),math.ceil(hi[0])],0,112);z0,z1=np.clip([math.floor(lo[1]),math.ceil(hi[1])],0,128)
    wh=int(np.count_nonzero(wet[z0:z1,x0:x1]))
    return {'plant_anchors':int(hits.sum()),'route_samples':int(rhits.sum()),'J_envelope':jh,'wet_cells':wh,'aabb_xz_m':[lo.tolist(),hi.tolist()]}

def substrate():
    b=basin();corn=b['corners'];mat=b['material'];cfg,plants=anchors()
    cells=np.zeros(mat.shape,dtype='u1');ix=np.clip(plants[:,0].astype(int),0,111);iz=np.clip(plants[:,1].astype(int),0,127)
    cells[iz,ix]=1
    r=route();rxy=np.c_[r['x'],r['z']];tree=cKDTree(rxy);z,x=np.mgrid[:128,:112]
    rd=tree.query(np.c_[x.ravel()+.5,z.ravel()+.5])[0].reshape(mat.shape)
    cells[rd<1.8]=2
    cells[np.hypot(x+.5-76.5,z+.5-121.5)<4.8]=3
    cells[b['water_kind']>0]=4
    labels=['optional-visible-accepted-substrate','protected-C-contact-triangles','protected-route-support-triangles','protected-J-contact-triangles','retained-D02-waterbed-contact']
    material={1:'grass_block_top',2:'dirt_path_top',3:'coarse_dirt',4:'gravel',5:'stone',6:'mud',7:'grass_block_top'}
    bodies={};grass=np.isin(mat,[1,7]);gdist=distance_transform_edt(grass)-distance_transform_edt(~grass)
    gz,gx=np.gradient(gdist)
    for zi in range(128):
        for xi in range(112):
            kind=int(cells[zi,xi]);tx=material[int(mat[zi,xi])];uvc=None;across=None
            if kind not in (3,4):
                if .65<rd[zi,xi]<1.55 and tx not in ('stone','gravel','mud'):
                    tx='path_trampling';ind=tree.query([xi+.5,zi+.5])[1];d=np.array([xi+.5-rxy[ind,0],0,zi+.5-rxy[ind,1]])
                    across=unit(d);uvc=np.array([xi+.5,float(corn[zi,xi].mean()),zi+.5])-across*(rd[zi,xi]-1.1)
                elif abs(gdist[zi,xi])<=1.01 and tx in ('grass_block_top','coarse_dirt'):
                    tx='grass_soil_pocket';across=unit([gx[zi,xi],0,gz[zi,xi]])
                    if np.linalg.norm(across)>.1:uvc=np.array([xi+.5,float(corn[zi,xi].mean()),zi+.5])-across*gdist[zi,xi]*.5
                    else:across=None
            key=(kind,tx)
            if key not in bodies:bodies[key]=Body(labels[kind]+'--'+tx,'accepted-support-retained' if kind else 'accepted-substrate-visible-unprotected',False,{'source':'basin.corners','new_shape':False})
            body=bodies[key];nw,ne,sw,se=corn[zi,xi]
            p=[[xi,nw,zi],[xi+1,ne,zi],[xi,sw,zi+1],[xi+1,se,zi+1]]
            for ids in [(0,2,3),(0,3,1)]:body.face([p[q] for q in ids],tx,uvc,across)
    # Individual accepted-cell discontinuities have side walls; none is smoothed.
    walls=Body('retained-substrate-discontinuity-and-domain-walls','accepted-support-retained',False)
    for zi in range(128):
        for xi in range(112):
            a=corn[zi,xi]
            if xi<111:
                d=corn[zi,xi+1]
                if a[1]!=d[0] or a[3]!=d[2]:
                    walls.face([[xi+1,a[1],zi],[xi+1,a[3],zi+1],[xi+1,d[2],zi+1],[xi+1,d[0],zi]],'dirt')
            if zi<127:
                d=corn[zi+1,xi]
                if a[2]!=d[0] or a[3]!=d[1]:
                    walls.face([[xi,a[2],zi+1],[xi,d[0],zi+1],[xi+1,d[1],zi+1],[xi+1,a[3],zi+1]],'dirt')
    return list(bodies.values())+[walls]

def control_body(d):
    poly=d.get('polygon') or octagon(*d['rect'],d.get('corner_cut',.13))
    if d.get('base')=='accepted-min':base=min(accepted_height(x,z) for x,z in poly)-1.4
    else:base=d['base']
    return prism(d['name'],poly,d['top'],base,d.get('material','stone'),d.get('side'),d.get('undercut',0),d.get('role','proposed-offroute-rock-body'))

def futaiwa(variant,params):
    bodies=substrate();checks=[]
    for d in params['futaiwa']['common']+params['futaiwa'][variant]:
        b=control_body(d);check=protected_aabb(b);check['name']=b.name
        if any([check['plant_anchors'],check['route_samples'],check['J_envelope'],check['wet_cells']]):
            raise ValueError('Protected-domain overlap: '+str(check))
        bodies.append(b);checks.append(check)
    return bodies,checks

def make_estuary(params):
    bodies=[control_body(d) for d in params['estuary']['bodies']]
    return bodies,[]
def make_coast(params):
    bodies=[control_body(d) for d in params['coast']['bodies']]
    return bodies,[]
def make_volcano(params):
    bodies=[control_body(d) for d in params['volcano']['bodies']]
    return bodies,[]

def export(scene,bodies,checks,params):
    textures=[{'name':n+'.png','id':str(i),'uuid':uid('texture/'+n),'relative_path':'../materials/tiles-256/'+n+'.png','path':'../materials/tiles-256/'+n+'.png','width':256,'height':256,'uv_width':256,'uv_height':256,'render_mode':'default','render_sides':'double','wrap_mode':'repeat','visible':True,'internal':False,'saved':True} for i,n in enumerate(NAMES)]
    elements=[b.export(scene) for b in bodies if b.faces]
    d={'meta':{'format_version':'4.10','model_format':'free','box_uv':False},'name':'D01 '+scene+' terrain design candidate','resolution':{'width':256,'height':256},'elements':elements,'outliner':[e['uuid'] for e in elements],'textures':textures,
       'unhandled_root_fields':{'world_origin_m':ORIGIN.tolist(),'blockbench_units_per_metre':16,'native_pixels_per_metre':16,'status':'DESIGN CANDIDATE / adoption pending / in-game and Blockbench editor unverified','source':'build_terrain.py + parameters.json','retained_substrate':'Accepted basin.corners only; no rejected47 terrain used' if scene.startswith('futaiwa') else 'none; independent named volumes','dynamic_water_or_weather_changed':False}}
    path=HERE/(scene+'.bbmodel')
    if path.exists():raise FileExistsError('Existing editable original preserved. Use a new scene name or explicitly move an obsolete draft first: '+str(path))
    dump(path,d)
    bbox=np.array([v for b in bodies for v in b.vertices]);metrics={'file':path.name,'sha256':sha(path),'body_count':len(elements),'closed_proposed_body_count':sum(b.closed for b in bodies),'face_count':sum(len(b.faces) for b in bodies),'triangle_count':sum(sum(len(f[0])-2 for f in b.faces) for b in bodies),'vertex_count':sum(len(b.vertices) for b in bodies),'bounds_world_m':[bbox.min(0).tolist(),bbox.max(0).tolist()],'zero_element_transforms':True,'uv_method':'Per planar triangle orthonormal basis, 16 pixels/metre. Local boundary patches retain metric scale. No face stretched to one tile.','protected_aabb_checks':checks,'semantic_body_index':[{'name':b.name,'role':b.role,'closed':b.closed,'faces':len(b.faces),'bounds_world_m':[np.min(b.vertices,axis=0).tolist(),np.max(b.vertices,axis=0).tolist()]} for b in bodies if b.faces]}
    dump(HERE/(scene+'-metrics.json'),metrics)
    print(scene,len(elements),metrics['triangle_count'],'triangles',flush=True)
    return metrics

def main():
    p=argparse.ArgumentParser();p.add_argument('--scene',choices=['all','futaiwa-a','futaiwa-b','estuary','coast','volcano'],default='all');args=p.parse_args()
    params=json.loads((HERE/'parameters.json').read_text());summary={}
    scenes=['futaiwa-a','futaiwa-b','estuary','coast','volcano'] if args.scene=='all' else [args.scene]
    for s in scenes:
        if s.startswith('futaiwa'):b,c=futaiwa(s[-1],params)
        else:b,c={'estuary':make_estuary,'coast':make_coast,'volcano':make_volcano}[s](params)
        summary[s]=export(s,b,c,params)
    previous_path=HERE/'generation-provenance.json'
    previous=json.loads(previous_path.read_text()) if previous_path.exists() else {'models':{}}
    old_models=previous.get('models',{})
    old_models.update({k:{x:v[x] for x in ['sha256','body_count','closed_proposed_body_count','face_count','triangle_count','bounds_world_m']} for k,v in summary.items()})
    dump(previous_path,{'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in [SOURCE/'basin.npz',SOURCE/'route.csv',HERE/'parameters.json',HERE/'protected-anchors.json',HERE/'build_terrain.py']},'models':old_models,'editor_ui_verified':False,'in_game_verified':False,'adoption':'pending','old47_mesh_used':False})

if __name__=='__main__':main()
