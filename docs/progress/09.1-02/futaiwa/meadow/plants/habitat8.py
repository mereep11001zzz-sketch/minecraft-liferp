"""Deterministic ecological siting in the archived Futaiwa basin. Coordinates are X/Z metres."""
from pathlib import Path
import json
import numpy as np
from scipy.ndimage import gaussian_filter,maximum_filter,map_coordinates,distance_transform_edt
D=Path(__file__).resolve().parent
W=D.parents[1]
S=8
def smooth(a,b,x):
 t=np.clip((x-a)/(b-a),0.,1.)
 return t*t*(3-2*t)
def sample(a,x,z):
 return map_coordinates(a.astype('f',copy=False),[z-.5,x-.5],order=1,mode='nearest',prefilter=False)
def surface(c,x,z):
 x=np.asarray(x);z=np.asarray(z);ix=x.astype(int);iz=z.astype(int);u=x-ix;v=z-iz
 a,b,e,d=np.moveaxis(c[iz,ix],-1,0)
 return a+np.where(u>=v,(b-a)*u+(d-b)*v,(d-e)*u+(e-a)*v)
def clearance(grid,aa,bb,r0,r1,pad=2):
 a=np.asarray(aa);b=np.asarray(bb);d=b-a
 x0,z0=np.maximum(0,np.floor((np.minimum(a,b)-pad)*S)).astype(int)
 x1,z1=np.minimum(grid.shape[::-1],np.ceil((np.maximum(a,b)+pad)*S)).astype(int)
 if x1<=x0 or z1<=z0:return
 z,x=(np.mgrid[z0:z1,x0:x1]+.5)/S
 t=np.clip(((x-a[0])*d[0]+(z-a[1])*d[1])/max(1e-8,d@d),0,1)
 gap=np.hypot(x-a[0]-t*d[0],z-a[1]-t*d[1])-r0-t*(r1-r0)
 np.minimum(grid[z0:z1,x0:x1],gap,out=grid[z0:z1,x0:x1])
def fields(work):
 earth=work/'palette/clean-run/wash-prepared/earth'
 f=dict(np.load(work/'eco3/floor/output/floor-fields.npz'))
 f7=dict(np.load(work/'forest7/floor/generated/diagnostic-fields.npz'))
 c=np.load(earth/'basin.npz')['corners'];route=np.genfromtxt(earth/'route.csv',delimiter=',',names=True)
 h,w=f['light'].shape
 road=np.full((h*S,w*S),100.,'f');wood=road.copy()
 points=np.column_stack([route['x'],route['z']])
 for a,b in zip(points[:-1],points[1:]):clearance(road,a,b,0,0,6)
 trees=json.loads((work/'form4/wood/wood-record.json').read_text())['objects']
 for rec in trees.values():
  pos=np.asarray(rec['origin'])[[0,2]]
  if rec['kind']=='log':
   ps=np.asarray(rec['log_points'])[:,[0,2]]
   for a,b in zip(ps[:-1],ps[1:]):clearance(wood,a,b,.35,.32)
  else:
   r=max(.10,rec.get('stem_width_m',.15)*.58)
   clearance(wood,pos,pos,r,r)
  for s in rec['segments']:
   if s['part'] in ('collar','stump_collar','exposed_root'):
    clearance(wood,np.array(s['start'])[[0,2]],np.array(s['end'])[[0,2]],s['w0']*.50+.08,s['w1']*.50+.08)
 protected=f7['protected'].astype(bool)|~np.isin(f['material'],[1,7])
 protected[[0,-1]]=True;protected[:,[0,-1]]=True
 safe=distance_transform_edt(np.repeat(np.repeat(~protected,S,0),S,1))/S-.15
 # Existing measured soil_depth represents rock fissures only. For turf use a documented retention index.
 depth=np.clip(.80*f['soil']+.20*f['hollow']+.12*(1-np.clip(f['slope'],0,1))-.11*f['slope'],0,1)
 suit=f7['grass'].astype(float)*(.69+.31*smooth(.27,.66,depth))
 # Distinct colonies follow the local maximum of potential establishment. Small isolation breaks close ties.
 noise=gaussian_filter(np.random.default_rng(8629).normal(size=(h,w)),.8)
 def peaks(score,threshold,width):
  metric=gaussian_filter(score,.59)+.0009*noise
  zz,xx=np.where((metric>=maximum_filter(metric,size=width))&(metric>threshold)&~protected)
  return np.column_stack([xx+.5,zz+.5])
 centers=peaks(suit,.18,7)
 gz,gx=np.gradient(f['h']);axis=np.arctan2(gz,gx)+np.pi/2
 def make_patches(points,arr,base,addition):
  x,z=points.T;ang=sample(axis,x,z);env=sample(arr,x,z)
  return np.column_stack([x,z,ang,base+addition*env,base*.72+addition*.66*env])
 gp=make_patches(centers,suit,2.4,2.0)
 # Flower nuclei are local seed families, not a uniform offset pattern on grass centres.
 fp=[]
 for species,key in enumerate(['sun_flower','edge_flower']):
  score=f[key]*(.50+.50*smooth(.25,.61,depth));score[protected]=0
  loc=peaks(score,.073 if species==0 else .043,5)
  p=make_patches(loc,score,1.38,1.82)
  fp.append(np.column_stack([p,np.full(len(p),species)]))
 return dict(f=f,c=c,road=road,wood=wood,safe=safe,depth=depth,suit=suit,
             gp=gp,fp=np.concatenate(fp),protected=protected,axis=axis)
def grid(a,x,z):
 return a[(z*S).astype(int),(x*S).astype(int)]
def patch_values(p,x,z):
 from scipy.spatial import cKDTree
 _,ix=cKDTree(p[:,:2]).query(np.stack([x,z],axis=1),k=min(6,len(p)))
 if ix.ndim==1:ix=ix[:,None]
 v=p[ix];dx=x[:,None]-v[:,:,0];dz=z[:,None]-v[:,:,1];ca=np.cos(v[:,:,2]);sa=np.sin(v[:,:,2])
 rx=(dx*ca+dz*sa)/v[:,:,3];rz=(-dx*sa+dz*ca)/v[:,:,4]
 rr=np.hypot(rx,rz);best=rr.argmin(axis=1);j=np.arange(len(x))
 return ix[j,best],rr[j,best],np.arctan2(dz[j,best],dx[j,best])
def produce(e):
 f=e['f'];h,w=f['light'].shape
 # Vegetative phase follows recruitment cohorts with a sheltered-maturity bias, not uniform rescaling.
 rng=np.random.default_rng(9052783)
 x=rng.uniform(1,w-1,350000);z=rng.uniform(1,h-1,len(x));pi,r,az=patch_values(e['gp'],x,z)
 eco=sample(e['suit'],x,z);dep=sample(e['depth'],x,z);L=sample(f['light'],x,z);M=sample(f['moisture'],x,z)
 rd=grid(e['road'],x,z);traffic=1-smooth(1.2,3.6,rd)
 core=np.clip(1-smooth(.32,1.13,r),0,1)
 rate=eco*(.070+.93*core**1.15)*(1-.79*traffic)
 choose=rng.random(len(x))<rate
 u=rng.random(len(x));mat=np.clip(.45*u+.35*dep+.21*L+.1*core-.25*traffic,0,1)
 hgt=(.17+.62*mat+.19*eco+.15*core)*(.60+.44*u)*(1-.60*traffic)
 wet=(M>.334)&(dep>.47)
 span=(.13+.29*mat+.11*(r>.64)+.09*wet)*(1-.53*traffic)
 # Worst possible lateral reach of crowns; physically protected cells buffer the visible tips as well.
 bound=span*1.22+.07
 choose &= (grid(e['safe'],x,z)>bound)&(grid(e['wood'],x,z)>bound+.10)&(rd>1.18+bound)&(eco>.022)&(L>.263)&(dep>.25)
 tilt=.20+.72*smooth(.45,1.04,r)*(r<1.40)
 stems=np.clip(np.floor(1+2.65*mat+1.22*core-.9*traffic).astype(int),1,4)
 seed=(mat>.65)&(eco>.27)&(traffic<.28)&(~wet)
 # u is a birth-cohort rank recorded in the file; actual height uses local conditions as well.
 g=np.column_stack([x,z,pi,r,az,eco,dep,L,M,traffic,mat,hgt,span,wet,stems,seed,tilt,u])[choose]
 flowers=[]
 for species in [0,1]:
  patch_ids=np.where(e['fp'][:,5]==species)[0];p=e['fp'][patch_ids];np_parent=105
  origin=np.repeat(np.arange(len(p)),np_parent);n=len(origin)
  theta=rng.random(n)*2*np.pi;r=np.sqrt(rng.random(n))*1.14
  ca=np.cos(p[origin,2]);sa=np.sin(p[origin,2]);u=r*np.cos(theta)*p[origin,3];v=r*np.sin(theta)*p[origin,4]
  x=p[origin,0]+u*ca-v*sa;z=p[origin,1]+u*sa+v*ca
  inside=(x>=1)&(x<w-1)&(z>=1)&(z<h-1)
  x=np.clip(x,1,w-1.001);z=np.clip(z,1,h-1.001)
  light=sample(f['light'],x,z);moist=sample(f['moisture'],x,z);deep=sample(e['depth'],x,z);road=grid(e['road'],x,z)
  affinity=sample(f[['sun_flower','edge_flower'][species]],x,z);support=smooth(.015,.25,affinity)
  competition=sample(e['suit'],x,z);age=rng.random(n)
  # A family has a dense seed shadow and irregular margin; neighbouring hollows still require own conditions.
  accept=inside&(rng.random(n)<(.10+.55*(1-smooth(.36,1.13,r)))*support)&(deep>.32)&(road>1.84)&(grid(e['safe'],x,z)>.28)&(grid(e['wood'],x,z)>.41)
  progress=np.clip(.79*age+.22*support+.10*light-.12*(1-smooth(1.6,3.2,road)),0,1)
  stage=np.digitize(progress,[.37,.61])
  # Same species produces below-canopy basal flowers and, when mature amid taller grass, high flowering stems.
  tall=(progress>.68)&(competition>.27)
  height=.095+.13*progress+.22*(species==1)+.58*tall+.075*competition
  flowers.append(np.column_stack([x,z,patch_ids[origin],r,theta,np.full(n,species),deep,light,moist,road,progress,height,stage,tall,competition,affinity])[accept])
 return g,np.concatenate(flowers)
GRASS_COLUMNS='x z parent r az suitability depth light moisture traffic maturity height span wet stems seed outward birth'.split()
FLOWER_COLUMNS='x z parent r az species depth light moisture road progress height stage tall competition affinity'.split()
