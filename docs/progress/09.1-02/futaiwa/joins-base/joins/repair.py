"""Repair paired junctions in the archived forest7 study mesh. Coordinates are metres."""
from pathlib import Path
import argparse, csv, hashlib, json
from collections import Counter
import numpy as np

D = Path(__file__).resolve().parent
W = D.parents[1]
SIDES = np.array([[0,1,1,0,1,0]]*4).reshape(-1)
PERMS = np.array([np.roll(np.arange(4)[::sign],i) for sign in [1,-1] for i in range(4)])

def hashfile(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def ground(c,x,z):
    i=np.floor(x).astype(int); j=np.floor(z).astype(int)
    u=x-i; v=z-j; a,b,k,d=np.moveaxis(c[j,i],-1,0)
    return a+np.where(u>=v,(b-a)*u+(d-b)*v,(d-k)*u+(k-a)*v)

def rings(q):
    """Face winding is shared across all four quads, independent of species."""
    t=q.reshape(4,6,3); r=np.stack([t[:,0,:],t[:,1,:]])
    mi=np.argmin(np.linalg.norm(q[:,None]-r[SIDES],axis=2),axis=1)
    assert np.max(abs(q-r[SIDES,mi]))==0
    return r.copy(),mi

def match(a,b):
    return PERMS[np.argmin(np.sum((a-b[PERMS])**2,axis=(1,2)))]

def recompute(v,changed):
    ts=np.flatnonzero(changed.reshape(-1,3).any(1))
    qq=v.reshape(-1,3,15); p=qq[ts,:,:3].astype('d')
    n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]); area=np.linalg.norm(n,axis=1)
    assert (area>1e-11).all(), (ts[area<=1e-11][:8], area.min())
    qq[ts,:,3:6]=(n/area[:,None])[:,None,:]
    return len(ts)

def edge_clearance(c,a,b):
    """Supremum on every piece of the triangle surface, both sides of a cell lip."""
    da=b-a; pts=[0.,1.]
    for val,dif in [(a[0],da[0]),(a[2],da[2]),(a[0]-a[2],da[0]-da[2])]:
        if abs(dif)<1e-12:continue
        for k in range(int(np.ceil(min(val,val+dif))),int(np.floor(max(val,val+dif)))+1):
            t=(k-val)/dif
            if 0<t<1:pts.append(t)
    ts=np.unique(pts)
    l=ts[:-1];h=ts[1:];eps=np.minimum((h-l)*.002,1e-6)
    # On each open piece g(x(t),z(t)) is affine. Exact one-sided limits
    # are extrapolated from interior points; include actual grid-tie heights.
    t0=l+eps;t1=h-eps
    def d(q):
        p=a+da*q[:,None];return p[:,1]-ground(c,p[:,0],p[:,2])
    y0=d(t0);y1=d(t1);der=(y1-y0)/(t1-t0)
    return float(max(d(ts).max(),(y0-der*eps).max(),(y1+der*eps).max()))

def fit_ring(a,r,c,start=-.012, retract=False):
    r=r.astype('d')
    def clear(v):return np.array([edge_clearance(c,p,q) for p,q in zip(v,np.roll(v,-1,axis=0))])
    before=clear(r);new=r.copy()
    if retract and before.max()>.10:
        # Preserve the outer base of the trunk on continuous soil. Where a corner
        # projects across a low ledge, pull the TREE foot back to soil before
        # its base reaches more than 10 cm below the original foot height.
        ctr=r.mean(0);weights=np.ones(4)
        for j in range(4):
            if r[j,1]-ground(c,r[j,0],r[j,2])<=.10:continue
            for w in np.arange(.98,-.001,-.02):
                p=ctr+(r[j]-ctr)*w
                if p[1]-ground(c,p[0],p[2])<=.10:
                    weights[j]=w;break
        new=ctr+(r-ctr)*weights[:,None]
        for attempt in range(55):
            e=clear(new)
            if max(e)<=.10001:break
            ids=np.flatnonzero(e>.10);idx=np.unique(np.r_[ids,(ids+1)%4]);weights[idx]=np.maximum(.01,weights[idx]-.02)
            new=ctr+(r-ctr)*weights[:,None]
    gy=ground(c,new[:,0],new[:,2])
    new[:,1]=np.minimum(new[:,1],gy+start)
    for k in range(len(r)):
        k1=(k+1)%len(r);more=edge_clearance(c,new[k],new[k1])-start
        if more>0:new[[k,k1],1]-=more
    return new.astype('f'),before

def record_case(rows,kind,key,p,s,point,before,after,**extra):
    rows.append(dict(kind=kind,id=key,parent=p,child=s,xyz=[round(float(x),6) for x in point],before_m=round(float(before),7),after_m=round(float(after),7),**extra))

def embed(ring,parent,previous,marker):
    # Test all 8 outward shell triangles and both end planes. A point strictly
    # on the inner side of EVERY bounding plane lies inside the closed tube
    # even when two triangles on a warped quad are not coplanar.
    lo,hi=parent[0].astype('d'),parent[1].astype('d')
    p=(lo.mean(0)+hi.mean(0))/2
    triangles=[]
    for j in range(4):
        k=(j+1)%4
        triangles.extend([[lo[j],hi[j],hi[k]],[lo[j],hi[k],lo[k]],[lo[j],hi[j],lo[k]],[hi[j],hi[k],lo[k]]])
    for rr in [lo,hi]:
        triangles.extend([[rr[0],rr[1],rr[2]],[rr[0],rr[2],rr[3]]])
    t=np.array(triangles);n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])
    n/=np.maximum(1e-12,np.linalg.norm(n,axis=1))[:,None]
    n[(n*(p-t[:,0])).sum(1)>0]*=-1
    def outside(a):return np.max(a@n.T-np.sum(t[:,0]*n,axis=1))
    was=outside(ring);margin=min(.0015,np.linalg.norm(lo[0]-lo[1])*.025)
    if was<=-margin:return ring,was,was
    v=hi.mean(0)-lo.mean(0)
    loc=np.clip((marker-lo.mean(0))@v/max(1e-12,v@v),.05,.95)
    rad=ring-ring.mean(0)
    for t0 in [loc,np.clip(loc,.12,.88),np.clip(loc,.25,.75),.5]:
        ctr=(1-t0)*lo.mean(0)+t0*hi.mean(0)
        lim=-(ctr@n.T-np.sum(t[:,0]*n,axis=1))-margin
        if lim.min()<=0: continue
        ext=np.max(rad@n.T,axis=0)
        scale=min(1,np.min(lim[ext>1e-9]/ext[ext>1e-9],initial=1))*.999
        if scale<.04:continue
        result=(ctr+rad*scale).astype('f'); err=outside(result)
        if err<0:return result,was,err
    return ring,was,was

def hard(a):
    s=a['segments']; return np.array([x['part'] in ['stem','sapling_axis','stump'] for x in s])
    
def attrs(v0,v):
    changed=np.any(v[:,:3]!=v0[:,:3],1)
    ntri=recompute(v,changed)
    return dict(moved_vertices=int(changed.sum()),modified_triangles=ntri,material_uv_aux_equal=bool(np.array_equal(v[:,6:],v0[:,6:])),same_shape=v.shape==v0.shape)

def run(args):
    root=args.work; out=args.out; out.mkdir(exist_ok=True,parents=True)
    def paths(key,path):return root/path
    data={k:root/p for k,p in {'wood':'forest7/wood/generated/wood.npy','leaves':'forest7/wood/generated/leaves.npy','floor':'forest7/floor/generated/extra.npy','herbs':'form4/ground/herbs.npy','trees':'form4/wood/wood-record.json','basin':'palette/clean-run/wash-prepared/earth/basin.npz','seats':'forest7/wood/generated/terminal-supports.json','herb_index':'form4/ground/herb-index.npy','plants':'eco3/floor/output/ground-roots.csv'}.items()}
    src={k:np.load(data[k],mmap_mode='r') for k in ['wood','leaves','floor','herbs']}
    vs={k:np.array(m) for k,m in src.items()}
    c=np.load(data['basin'])['corners']
    trees=json.loads(data['trees'].read_text())['objects']; cases=[]; parts={}
    for key,tree in trees.items():
        a,b=tree['new'];v=vs['wood'][a:b]
        seg=tree['segments'];ns=len(seg)
        raw=np.flatnonzero((v[:,8]>=8)&(v[:,8]<=10))[-24*ns:].reshape(ns,24)
        rr=[];mapper=[]
        for ix in raw:
            r,m=rings(v[ix,:3]);rr.append(r);mapper.append(m)
        rr=np.array(rr);orig=rr.copy()
        end=np.array([g['end'] for g in seg]);start=np.array([g['start'] for g in seg]);parents=[g['parent'] for g in seg]
        ps=np.where(hard(tree))[0]
        continuation={}
        for i,p in enumerate(parents):
            if p is None or np.linalg.norm(start[i]-end[p])>1e-4:continue
            weight=np.abs(seg[p]['w1']-seg[i]['w0'])/max(.02,seg[p]['w1'])
            priority=weight+(.0 if seg[i]['part']==seg[p]['part'] else .001)
            if p not in continuation or priority<continuation[p][0]:continuation[p]=(priority,i)
        for p,(_,i) in continuation.items():
            perm=match(rr[p,1],rr[i,0]); antes=np.linalg.norm(rr[p,1]-rr[i,0,perm],axis=1).max()
            shared=(rr[p,1]+rr[i,0,perm])*.5
            rr[p,1]=shared;rr[i,0,perm]=shared
            record_case(cases,'shared_ring',key,p,i,start[i],antes,0,part=seg[i]['part'])
        for i,p in enumerate(parents):
            name=seg[i]['part']
            if name in ['stem','sapling_axis','stump'] and p is None:
                r,delta=fit_ring(i,rr[i,0],c,retract=True)
                rr[i,0]=r
                record_case(cases,'stem_soil',key,p,i,start[i],max(delta),max(edge_clearance(c,aa.astype("d"),bb.astype("d")) for aa,bb in zip(r,np.roll(r,-1,axis=0))),part=name)
            if name in ['exposed_root','collar','stump_collar'] and not any(t==i for t in parents):
                r,delta=fit_ring(i,rr[i,1],c);rr[i,1]=r
                record_case(cases,'root_tip',key,p,i,end[i],max(delta),max(edge_clearance(c,aa.astype("d"),bb.astype("d")) for aa,bb in zip(r,np.roll(r,-1,axis=0))),part=name)
        for i,p in enumerate(parents):
            name=seg[i]['part']
            if p is None and name in ['exposed_root','collar']:
                p=int(ps[np.argmin([abs((start[j,1]+end[j,1])*.5-start[i,1]) for j in ps])])
            if p is None or (p in continuation and continuation[p][1]==i):continue
            r,was,new=embed(rr[i,0],rr[p],orig[p],start[i])
            rr[i,0]=r
            record_case(cases,'socket',key,p,i,start[i],was,new,part=name)
        for i in range(ns):
            v[raw[i],:3]=rr[i][SIDES,mapper[i]]
        parts[key]=dict(raw=raw+a,rr=rr,seg=seg)
    shoot=vs['leaves'];woodix=np.flatnonzero((shoot[:,8]>=8)&(shoot[:,8]<=10));origin=int(woodix.min())
    assert (np.diff(woodix)==1).all()
    seat=json.loads(data['seats'].read_text())['rows'];unique={}
    for row in seat:
        if row[7]=='reach': unique.setdefault(row[5],row)
    for off,row in sorted(unique.items()):
        q0=shoot[origin+off:origin+off+48]
        r,m=rings(q0[:24,:3]);s,n=rings(q0[24:,:3]);perm=match(r[1],s[0]);was=np.linalg.norm(r[1]-s[0,perm],axis=1).max()
        sh=(r[1]+s[0,perm])*.5;r[1]=sh;s[0,perm]=sh
        record_case(cases,'shoot_bend',row[0],row[8],off,sh.mean(0),was,0)
        p=row[8];r[0],was,new=embed(r[0],parts[row[0]]['rr'][p],None,r[0].mean(0))
        record_case(cases,'shoot_socket',row[0],p,off,r[0].mean(0),was,new)
        q0[:24,:3]=r[SIDES,m];q0[24:,:3]=s[SIDES,n]
    floor=vs['floor'];grass=np.where((floor[:,8]>=185)&(floor[:,8]<=187))[0];assert grass[0]==0 and np.max(np.diff(grass))==1
    tri=floor[:len(grass)].reshape(-1,3,15);j=0
    while j<len(tri):
        # Within each whorl, blade triangles are serialized one strip at a time.
        # The next strip starts with the exact same midpoint and right foot.
        nm=np.flatnonzero(np.all(tri[j+1:,0,:3]==tri[j,2,:3],1)&np.all(tri[j+1:,1,:3]==tri[j,1,:3],1))
        n=int(nm[0])+1
        assert np.array_equal(tri[j:j+n,2,:3],tri[j+n:j+2*n,0,:3])
        group=tri[j:j+n];right=group[:,1,:3].copy()
        for v in (group[:,0,:3],group[:,1,:3]):
            geo=ground(c,v[:,0].astype('d'),v[:,2].astype('d')); before=v[:,1]-geo
            v[:,1]=np.minimum(v[:,1],geo-.009)
            for k in np.flatnonzero(before>.025):
                record_case(cases,'grass_foot',str(j+int(k)),None,None,v[k],before[k],v[k,1]-geo[k])
        points=group[:,:2,:3].astype('d')
        # Within a single terrain triangle, endpoint checks are exact.
        floors=np.floor(points[:,:,[0,2]]);diag=np.floor(points[:,:,0]-points[:,:,2])
        crosses=np.any(floors[:,0]!=floors[:,1],axis=1)|(diag[:,0]!=diag[:,1])
        for k in np.flatnonzero(crosses):
            pa,pb=points[k];diff=edge_clearance(c,pa,pb)+.009
            if diff>0:group[k,:2,1]-=diff
        tri[j+n:j+2*n,1,:3]=group[:,1,:3];j+=5*n
    her=vs['herbs'];hix=np.load(data['herb_index'])
    with data['plants'].open() as f:rows=list(csv.DictReader(f))
    for ix,(row,(lo,hi)) in enumerate(zip(rows,hix)):
        if row['group']=='reference' or row['kind'] in ('wood_fungus','litter_fungus'):continue
        hv=her[lo:hi];hy=float(row['y'])
        feet=np.abs(hv[:,1]-hy)<.00012
        if row['kind'] in ('edge_flower','sun_flower'):feet|=(np.abs(hv[:,1]-(hy-.008))<.00012)&(hv[:,8]==50)
        if not feet.any():continue
        v=hv[feet,:3];gt=ground(c,v[:,0].astype('d'),v[:,2].astype('d'));dy=v[:,1]-gt
        v[:,1]=np.minimum(v[:,1],gt-.009);hv[feet,:3]=v
        record_case(cases,'herb_foot',str(ix),None,None,v[np.argmax(dy)],max(dy),max(v[:,1]-gt),part=row['kind'])
    audit={'input_sha256':{k:hashfile(p) for k,p in data.items()},'outputs':{},'types':{},'tree_count_by_kind':dict(Counter(t['kind'] for t in trees.values()))}
    for k,v in vs.items():
        audit['outputs'][k]=attrs(src[k],v);np.save(out/(k+'.npy'),v)
        audit['outputs'][k]['sha256']=hashfile(out/(k+'.npy'))
    for k in sorted(set(t['kind'] for t in cases)):
        vals=[s for s in cases if s['kind']==k];audit['types'][k]=dict(count=len(vals),positive_before=sum(s['before_m']>0.00002 for s in vals),positive_after=sum(s['after_m']>0.00002 for s in vals),max_before_m=max(s['before_m'] for s in vals),max_after_m=max(s['after_m'] for s in vals))
    (out/'audit.json').write_text(json.dumps(audit,indent=2))
    (out/'cases.json').write_text(json.dumps(cases,separators=(',',':')))
    print(json.dumps(audit['types'],indent=2),flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--work',type=Path,default=W);ap.add_argument('--out',type=Path,default=D/'generated');run(ap.parse_args())
