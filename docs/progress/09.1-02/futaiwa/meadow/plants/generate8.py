"""Build independent design meshes; no game or MOD assets are written."""
from pathlib import Path
import argparse,json,hashlib
import numpy as np
from habitat8 import D,W,fields,produce,surface,grid,GRASS_COLUMNS,FLOWER_COLUMNS
UP=np.array([0,1,0])
def unit(phi):return np.stack((np.cos(phi),np.zeros_like(phi),np.sin(phi)),axis=-1)
def times(v,scalar):return v*np.asarray(scalar)[...,None]
def xyz(x,y,z):return np.column_stack([x,y,z])
def basis(v):
 axis=v/np.linalg.norm(v,axis=1)[:,None];left=np.cross(axis,[0,0,1]);k=np.linalg.norm(left,axis=1);left/=np.maximum(1e-9,k[:,None]);right=np.cross(axis,left)
 return left,right
class Mesh:
 def __init__(self,e,positions):
  self.e=e;self.pos=positions;self.sections=[];self.ids=[];self.connection={};self.maximum={};self.attached=0
 def tri(self,q,a,b,c,mat):
  pts=np.stack((a,b,c),axis=1)
  if not len(q):return
  norm=np.cross(b-a,c-a);area=np.linalg.norm(norm,axis=1)
  if area.min()<1e-11:raise ValueError(f'Degenerate triangle {mat}')
  norm/=area[:,None]
  vs=np.zeros((len(q),3,15),dtype=np.float32)
  vs[:,:,:3]=pts;vs[:,:,3:6]=norm[:,None,:]
  # Metric planar mapping in the dominant projection. All layers span four metres per 64 pixels.
  dom=np.argmax(np.abs(norm),axis=1)
  vs[:,:,6]=np.where((dom==0)[:,None],pts[:,:,2],pts[:,:,0])/4
  vs[:,:,7]=np.where((dom==1)[:,None],pts[:,:,2],pts[:,:,1])/4
  vs[:,:,8]=np.broadcast_to(mat,(len(q),))[:,None];vs[:,:,9:12]=1
  self.sections.append(vs.reshape(-1,15));self.ids.append(q.astype('int32'))
 def join(self,name,a,b):
  if not len(a):return
  err=float(np.max(np.linalg.norm(a-b,axis=1)))
  self.connection[name]=self.connection.get(name,0)+len(a);self.maximum[name]=max(self.maximum.get(name,0.),err)
  if err>1e-6:raise ValueError(f'Detached {name} {err}')
 def rod(self,q,a,b,r0,r1,mat,end=False):
  if not len(q):return
  l,t=basis(b-a);quad=[l,t,-l,-t]
  # Intersecting axial joints are hidden inside the two volumes. Cap centres are explicit vertices.
  for side in range(4):
   d0=quad[side];d1=quad[(side+1)%4]
   a0=a+times(d0,r0);a1=a+times(d1,r0);b0=b+times(d0,r1);b1=b+times(d1,r1)
   self.tri(q,a0,a1,b0,mat);self.tri(q,b0,a1,b1,mat)
   if end:self.tri(q,b0,b1,b,mat)
 def leaf(self,q,attach,fore,reach,rise,width,fall,mat):
  if not len(q):return
  side=np.cross(fore,UP);root=attach.copy()
  k=root+times(fore,reach*.20)+times(UP,rise*.40)
  arch=root+times(fore,reach*.63)+times(UP,rise)
  tip=root+times(fore,reach)+times(UP,rise*fall)
  # The lower and outer blade occupy different depths. In the wet species a folded ridge is steeper.
  zo=np.broadcast_to(mat,(len(q),))
  keel=np.where((zo==206)|(zo==209),.25,.10)
  left=k-times(side,width*.46);right=k+times(side,width*.46)
  lo=arch-times(side,width*.37);ro=arch+times(side,width*.37);spine=arch+times(UP,keel*width)
  self.tri(q,root,left,right,mat);self.tri(q,left,lo,spine,mat);self.tri(q,left,spine,right,mat)
  self.tri(q,right,spine,ro,mat);self.tri(q,lo,tip,spine,mat);self.tri(q,spine,tip,ro,mat)
  self.join('leaf insertion on parent axis',attach,root)
 def grain(self,q,node,direction,height,width):
  side=np.cross(direction,UP);neck=node.copy()
  mid=neck+times(direction,height*.27)+times(UP,height*.54);tip=neck+times(direction,height*.43)+times(UP,height)
  pos=[mid+times(side,width),mid+times(direction,width*.56),mid-times(side,width),mid-times(direction,width*.56)]
  for j in range(4):
   a=pos[j];b=pos[(j+1)%4];self.tri(q,neck,b,a,208);self.tri(q,a,b,tip,208)
  self.join('spikelet to rachis',node,neck)
 def root(self,q,depth):
  x,z=self.pos[q,:2].T;y=surface(self.e['c'],x,z)
  a=xyz(x,y-depth,z);self.join('buried base to archived support',a+times(UP,depth),xyz(x,y,z))
  return a
 def save(self,out,stem):
  V=np.concatenate(self.sections);self.sections.clear();ids=np.concatenate(self.ids);self.ids.clear()
  np.save(out/f'{stem}.npy',V);np.save(out/f'{stem}-owners.npy',ids)
  x,_,z=V[:,:3].T;hard=self.e['protected'][z.astype(int),x.astype(int)];wo=grid(self.e['wood'],x,z);road=grid(self.e['road'],x,z)
  qc={'plants':len(self.pos),'triangles':len(ids),'connections':self.connection,'max_anchor_error_m':self.maximum,
      'vertices_on_protected_cells':int(hard.sum()),'vertices_inside_wood_buffer':int((wo<0).sum()),'vertices_in_route_core':int((road<1.14).sum()),
      'min_route_m':float(road.min()),'min_wood_gap_m':float(wo.min()),'file_sha256':hashlib.sha256(memoryview(V)).hexdigest()}
  assert not hard.any() and np.min(wo)>=-.0001 and road.min()>=1.14
  return qc
def grass(e,p,out):
 m=Mesh(e,p);rng=np.random.default_rng(928844)
 phi=rng.random(len(p))*2*np.pi;wet=p[:,13]>0;angle=p[:,4];turn=p[:,16]
 for tiller in range(4):
  q=np.flatnonzero(p[:,14]>tiller);n=len(q)
  if not n:continue
  H=p[q,11];span=p[q,12];mature=p[q,10];w=wet[q];ori=phi[q]+2.39996*tiller+rng.uniform(-.3,.3,n)
  # At the unshaded edge the plant opens along the outward vector; the inherited fan pattern remains.
  d=unit(ori)+times(unit(angle[q]),turn[q]*(.36+.63*(p[q,3]>.68)));d/=np.linalg.norm(d,axis=1)[:,None]
  base=m.root(q,.036)
  h=H*(.49+.49*rng.random(n))*(1-.063*tiller);s=span*(.86+.14*rng.random(n))
  tiller_tip=base+times(d,s*.22)+times(UP,.08+h*np.where(w,.27,.44))
  radius=np.maximum(.013,.043*h)
  m.rod(q,base,tiller_tip,radius,radius*.56,207)
  count=2+(mature>.60).astype(int)
  for j in range(3):
   keep=j<count;ii=np.flatnonzero(keep);k=q[ii];wet_j=w[ii];u=[.24,.49,.81][j]
   node=base[ii]+(tiller_tip[ii]-base[ii])*u
   # Grass 1 has two ranks of blades along each sheath. Grass 2 unfolds as three keeled fans.
   bearing=np.arctan2(d[ii,2],d[ii,0])+np.where(wet_j,(j-1)*1.43,np.array([-.88,1.98,.03])[j])+rng.uniform(-.18,.18,len(k))
   lead=unit(bearing);outward=times(unit(angle[k]),turn[k]*np.where(p[k,3]>.64,.89,.23))
   lead+=outward;lead/=np.linalg.norm(lead,axis=1)[:,None]
   length=s[ii]*([.81,.92,.57][j])*(1+.085*wet_j)
   rise=h[ii]*([.43,.62,.83][j])*(1+.12*wet_j)
   width=np.minimum(.142,.062+.061*mature[ii]+.016*wet_j)*([.97,1.06,.79][j])
   m.leaf(k,node,lead,length,rise,width,.50+.31*(1-wet_j)+.06*rng.random(len(k)),np.where(wet_j,206,205))
  if tiller==0:
   ii=np.flatnonzero(p[q,15]>.5);k=q[ii]
   if not len(k):continue
   seg_start=tiller_tip[ii];end=seg_start+times(UP,h[ii]*.81)+times(d[ii],s[ii]*.16)
   m.rod(k,seg_start,end,radius[ii]*.54,radius[ii]*.22,207,end=True)
   m.join('seed rachis to fertile tiller',tiller_tip[ii],seg_start)
   for j in range(4):
    u=.61+.12*j;node=seg_start+(end-seg_start)*u;fore=unit(ori[ii]+(j%2)*np.pi)
    m.grain(k,node,fore,np.maximum(.048,h[ii]*(.095-.006*j)),np.maximum(.016,h[ii]*.034))
 return m.save(out,'grass')
def flowers(e,p,out):
 m=Mesh(e,p);rng=np.random.default_rng(752838)
 q=np.arange(len(p));phi=rng.random(len(p))*2*np.pi
 species=p[:,5];stage=p[:,12].astype(int);height=p[:,11];start=m.root(q,.039)
 end=start+times(unit(phi),(.014+.045*p[:,10]))+times(UP,.050+height*np.where(stage==0,.51,.96))
 m.rod(q,start,end,.020+.006*p[:,10],.011+.007*p[:,10],210,end=True)
 for j in range(4):
  mask=(j<2+(species==0)+(p[:,10]>.6));k=np.where(mask)[0]
  fr=(.10 if j<2 else .31+.13*(j-2))*np.where(species[k]==0,.83,1.27)
  node=start[k]+times(end[k]-start[k],fr);fore=unit(phi[k]+j*2.4)
  reach=.052+.072*p[k,10]+.032*(species[k]==0)
  m.leaf(k,node,fore,reach,.055+.074*p[k,10],.040+.034*(species[k]==0),.49,209)
 # Pale wheel flowers have slightly alternating rays; the amber cup lifts its petal tips around the disc.
 k=np.flatnonzero(stage==2);head=end[k];sp=species[k];axis=unit(phi[k]);r=.024+.009*p[k,10]
 cup=head+times(UP,.018+.007*sp)
 m.rod(k,head,cup,.009,r,215,end=True);m.join('receptacle to flowering stem',end[k],head)
 disc=cup+times(UP,.016+.008*(1-sp));m.rod(k,cup,disc,r,r*.80,213,end=True)
 m.join('disc to receptacle',cup,disc-times(UP,.016+.008*(1-sp)))
 for j in range(7):
  use=(j<np.where(sp==0,7,5));kk=k[use];s=species[kk]
  fore=unit(phi[kk]+2*np.pi*j/np.where(s==0,7,5));side=np.cross(fore,UP)
  # Each visible ray starts inside the capped receptacle and stays connected to its centre disk.
  node=cup[use]+times(fore,r[use]*.45);shoulder=node+times(fore,.034+.004*s)+times(UP,.010+.024*s)
  reach=.066+.038*p[kk,10]+.007*(j%2);outer=node+times(fore,reach)+times(UP,.009+.046*s)
  width=.025+.008*s;left=shoulder-times(side,width*.86);right=shoulder+times(side,width*.86)
  x=outer-times(side,width*.57);y=outer+times(side,width*.57)
  mat=np.where(s==0,211,212)
  m.tri(kk,node,left,right,mat);m.tri(kk,left,x,right,mat);m.tri(kk,right,x,y,mat)
  if len(kk):
   dist=np.linalg.norm(node-cup[use],axis=1)
   assert np.all(dist<r[use])
   m.join('petal insertion inside receptacle',node,cup[use]+times(fore,r[use]*.45))
 k=np.where(stage==1)[0]
 if len(k):
  node=end[k];mid=node+times(UP,.027);tip=mid+times(UP,.042)
  m.rod(k,node,mid,.010,.030,215,end=True);m.rod(k,mid,tip,.030,.010,214,end=True)
  m.join('bud base to stem',end[k],node)
 return m.save(out,'flowers')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--work',type=Path,default=W);p.add_argument('--out',type=Path,default=D/'generated');args=p.parse_args()
 e=fields(args.work);g,f=produce(e);args.out.mkdir(exist_ok=True,parents=True)
 np.savez_compressed(args.out/'plants.npz',grass=g,flowers=f,grass_patches=e['gp'],flower_patches=e['fp'],grass_columns=GRASS_COLUMNS,flower_columns=FLOWER_COLUMNS)
 a=grass(e,g,args.out);b=flowers(e,f,args.out)
 qc={'grass':a,'flowers':b,'seed_heads':int(g[:,15].sum()),'core_rule':'elliptical distance <= .40 and local suitability >= .50','rim_rule':'.68 <= elliptical distance <= 1.00','flower_stages':[np.bincount(f[f[:,5]==s,12].astype(int),minlength=3).tolist()for s in [0,1]],'grass_species_population':np.bincount(g[:,13].astype(int)).tolist()}
 (args.out/'qa.json').write_text(json.dumps(qc,indent=2))
 print(json.dumps(qc,indent=2))
