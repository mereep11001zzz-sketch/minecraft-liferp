"""Independent QA on float32 exported triangles. No regeneration or geometry changes."""
from pathlib import Path
import json,sys
import numpy as np
from habitat8 import W,D,surface
def rods(t,counts):
 runs=[];i=0
 for end_cap in counts:
  count=12 if end_cap else 8;part=t[i:i+count];i+=count
  if len(part)!=count:raise ValueError('Missing rod face')
  ix=np.arange(0,count,3 if end_cap else 2)
  lo=part[ix,0];hi=part[ix,2];a=lo.mean(axis=0);b=hi.mean(axis=0)
  runs.append((a,b,np.mean(np.linalg.norm(lo-a,axis=1)),np.mean(np.linalg.norm(hi-b,axis=1)),lo,hi))
 assert i==len(t)
 return runs
def outside(points,rods):
 if not len(points):return np.empty(0)
 gaps=[]
 for a,b,r0,r1,_,_ in rods:
  v=b-a;dd=np.linalg.norm(v);t=((points-a)@v)/(dd*dd)
  perp=np.linalg.norm(points-a-t[:,None]*v,axis=1)
  # Conservative incircle of the actual quadrilateral is entirely inside the visible volume.
  radius=(r0+(r1-r0)*np.clip(t,0,1))/np.sqrt(2.)
  gaps.append(np.maximum.reduce([-dd*t,dd*(t-1),perp-radius,np.zeros_like(t)]))
 return np.min(gaps,axis=0)
def signd(C,p):return p[:,1]-surface(C,p[:,0],p[:,2])
def run(out=D/'generated',work=W):
 plants=np.load(out/'plants.npz');C=np.load(work/'palette/clean-run/wash-prepared/earth/basin.npz')['corners']
 report={}
 for family in ['grass','flowers']:
  records=plants[family];owners=np.load(out/(family+'-owners.npy'))
  mesh=np.load(out/(family+'.npy'),mmap_mode='r').reshape(-1,3,15)
  sort=np.argsort(owners,kind='stable');ranges=np.searchsorted(owners[sort],np.arange(len(records)+1));stats={}
  def audit(kind,res,threshold=.00005):
   score=np.asarray(res)
   if not score.size:return
   st=stats.setdefault(kind,{'tested':0,'failures':0,'max_gap_m':0.})
   st['tested']+=int(score.size);st['failures']+=int(np.count_nonzero(score>threshold));st['max_gap_m']=max(st['max_gap_m'],float(score.max()))
  stage_health=[]
  for owner,row in enumerate(records):
   t=mesh[sort[ranges[owner]:ranges[owner+1]]]
   ids=t[:,0,8];a=t[:,:,:3].astype('d');select=lambda *mat:a[np.isin(ids,mat)]
   checks=[]
   if family=='grass':
    count=int(row[14]);has_seed=row[15]>.5;stem_parts=rods(select(207),[False]+([True] if has_seed else [])+[False]*(count-1))
    basal=[stem_parts[0]]+stem_parts[1+int(has_seed):]
    audit('blade tips of insertion triangles inside sheath',outside(select(205,206)[::6,0],basal))
    if has_seed:
     seedrod=stem_parts[1]
     audit('rachis base on sheath end',np.array([np.linalg.norm(seedrod[0]-basal[0][1])]))
     audit('spikelet base inside rachis',outside(select(208)[::8,0],[seedrod]))
   else:
    basal=rods(select(210),[True]);audit('foliage insertion inside flowering herb stem',outside(select(209)[::6,0],basal))
    stage=int(row[12])
    if stage>0:
     cup=rods(select(215),[True]);audit('calyx base meets stem cap',np.array([np.linalg.norm(cup[0][0]-basal[0][1])]))
     head=rods(select(213 if stage==2 else 214),[True])
     audit('disc or bud base meets calyx',np.array([np.linalg.norm(cup[0][1]-head[0][0])]))
     if stage==2:
      audit('petal root inside receptacle',outside(select(211,212)[::3,0],cup))
   # Closed rings must cross the original surface. The basal centre must lie on the saved vertical below ground.
   for a0,b,r0,r1,lo,hi in basal:
    x,z=row[:2];base_height=float(surface(C,np.array([x]),np.array([z]))[0])
    audit('buried basal axis recovers archived ground',np.array([abs(base_height-a0[1]-(.036 if family=='grass' else .039))]))
    audit('basal ring crosses support',np.array([max(0.,float(signd(C,lo).min()),-float(signd(C,hi).max()))]))
   # Coincident triangles are checked ignoring winding within the same plant.
   stride=np.ascontiguousarray(a.astype('f')).view(np.dtype((np.void,12))).reshape(-1,3)
   canon=np.sort(stride,axis=1);keys=np.ascontiguousarray(canon).view(np.dtype((np.void,36))).ravel()
   st=stats.setdefault('duplicate faces within plant',{'tested':0,'failures':0})
   st['tested']+=len(keys);st['failures']+=len(keys)-len(np.unique(keys))
  report[family]=stats
 (out/'geometry-verification.json').write_text(json.dumps(report,indent=2))
 print(json.dumps(report,indent=2))
 if any(v['failures'] for family in report.values() for v in family.values()):sys.exit(1)
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=D/'generated');p.add_argument('--work',type=Path,default=W);a=p.parse_args();run(a.out,a.work)
