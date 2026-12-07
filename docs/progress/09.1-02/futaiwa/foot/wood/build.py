"""Build the low woody surface of T076-121 using the four existing upper corners and three original root bearings."""
from pathlib import Path
import argparse,hashlib,json
import numpy as np

D=Path(__file__).resolve().parent
W=D.parents[1]
KEY='T076-121'
def filehash(path):
    with open(path,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def ground(c,x,z):
    x=np.asarray(x); z=np.asarray(z)
    i=x.astype(int);j=z.astype(int);u=x-i;v=z-j
    a,b,e,d=np.moveaxis(c[j,i],-1,0)
    return a+np.where(u>=v,(b-a)*u+(d-b)*v,(d-e)*u+(e-a)*v)

def segment_clearance(c,a,b):
    """Check both one-sided limits at every triangulation and voxel-boundary crossing."""
    d=b-a; knots=[0.,1.]
    for start,delta in ((a[0],d[0]),(a[2],d[2]),(a[0]-a[2],d[0]-d[2])):
        if abs(delta)<1.e-13:continue
        for n in range(int(np.ceil(min(start,start+delta))),int(np.floor(max(start,start+delta)))+1):
            at=(n-start)/delta
            if 0<at<1:knots.append(at)
    ts=np.unique(knots);lo,hi=ts[:-1],ts[1:];eps=np.minimum((hi-lo)/5.,1.e-6)
    def dist(t):
        xyz=a+t[:,None]*d
        return xyz[:,1]-ground(c,xyz[:,0],xyz[:,2])
    start=dist(lo+eps);end=dist(hi-eps);slope=(end-start)/(hi-lo-2*eps)
    return float(max(dist(ts).max(),(start-eps*slope).max(),(end+eps*slope).max()))

def nrm(v):return v/max(np.linalg.norm(v),1.e-12)

def build(archive,record,basin,out):
    out.mkdir(parents=True,exist_ok=True);w=np.load(archive,mmap_mode='r')
    tree=json.loads(record.read_text())['objects'][KEY]
    lo,hi=tree['new'];seg=tree['segments']
    slots=np.where(np.isin(w[lo:hi,8],[8,9,10]))[0][-24*len(seg):].reshape(-1,24)+lo
    a,b=int(slots[0,0]),int(slots[9,-1])+1
    assert np.array_equal(slots[:10].flatten(),np.arange(a,b)) and all(z['part']=='collar' for z in seg[:9]) and seg[9]['part']=='stem'
    old=w[a:b].copy()
    quads=w[slots[10]].reshape(4,6,15)
    top=quads[:,0,:3].astype('d');ctr=top[:,[0,2]].mean(0)
    from geometry9 import body as make
    c=np.load(basin)['corners']
    outmesh,xyz,faces,top,ring_ids,groups,roots,rates=make(top,quads,seg,c,ground,segment_clearance)
    tris=faces.tolist();feet=ring_ids[-1];np.save(out/'foot.npy',outmesh)
    body=np.concatenate([w[lo:a],outmesh,w[b:hi]])
    body=body[np.isin(body[:,8],[8,9,10,30])];np.save(out/'body.npy',body)
    landmarks=dict(source_tree=KEY,old_parent_file_sha256=filehash(archive),source_T_range=[lo,hi],replace_rows=[a,b],unchanged_upper_segment=10,top=xyz[:4].tolist(),feet=xyz[feet].tolist(),roots=roots,earth_sha256=filehash(basin),xyz=xyz.tolist(),tris=faces.tolist(),face_groups=groups,rings=[x.tolist() for x in ring_ids],ring_progress=rates,units='m, Y up, angles from +X toward +Z',vertices_n=len(outmesh),triangles_n=len(tris),old_triangles=(b-a)//3,new_triangles=len(tris),foot_sha256=filehash(out/'foot.npy'),full_tree_body_sha256=filehash(out/'body.npy'))
    (out/'interval.json').write_text(json.dumps(landmarks,indent=2))
    return landmarks
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--archive',type=Path,default=W/'meadow8/joins/generated/wood.npy')
    ap.add_argument('--record',type=Path,default=W/'form4/wood/wood-record.json')
    ap.add_argument('--basin',type=Path,default=W/'palette/clean-run/wash-prepared/earth/basin.npz')
    ap.add_argument('--out',type=Path,default=D/'generated')
    a=ap.parse_args();q=build(a.archive,a.record,a.basin,a.out);print(q['replace_rows'],q['triangles_n'],q['roots'])
