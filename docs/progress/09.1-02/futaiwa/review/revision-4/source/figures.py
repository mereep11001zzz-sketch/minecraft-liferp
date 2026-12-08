"""CPU-only comparison from the adopted Futaiwa mesh (metres)."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parents[1]
REVIEW = OUT.parent
sys.path[:0] = [str(REVIEW/'revision-3/source'), str(REVIEW/'source')]
from render import camera, layer, terrain, ground_height
from model import Model, revised_trees
from thickness import LEAF_IDS, swatch

def read(path):
    return json.loads(path.read_text(encoding='utf8'))

def side(ring):
    return np.linalg.norm(ring-np.roll(ring, 1, axis=0), axis=1).mean()

def profile_strip(rings):
    faces = []
    for lo, hi in zip(rings, rings[1:]):
        for j in range(4):
            k = (j+1)%4
            faces.extend([[lo[j],hi[j],hi[k]], [lo[j],hi[k],lo[k]]])
    tip = rings[-1]
    faces.extend([[tip[0],tip[1],tip[2]], [tip[0],tip[2],tip[3]]])
    pts = np.asarray(faces, dtype='f4')
    assert np.min(np.linalg.norm(np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0]),axis=1))>1e-7
    return pts

class Wood(Model):
    def crown(self,*args):
        pass

def repair_leader(tree, key, rows, config, height, geom, world=False):
    origin = np.array(tree['origin'])
    stem = [i for i,s in enumerate(tree['segments']) if s['part']=='stem']
    i,j = stem[-2:]
    bark = rows[:,:3].reshape(-1,8,3,3)
    old, _ = revised_trees({key:tree},config,height,True,Wood())
    leader = old[48:60]
    tip = leader[[2,2,2,3],[0,1,2,2]]
    old_base = leader[[0,0,0,1],[0,1,2,2]]
    start,mid = geom.rings(bark[i].reshape(-1,3))[0]
    head = geom.rings(bark[j].reshape(-1,3))[0][1]
    end = tip[geom.match(start-start.mean(0),tip-tip.mean(0))]
    base = start.mean(0)
    summit = end.mean(0)
    pivot = head.mean(0)
    fractions = [.25,.32,.39,.55,.62,.69,.73,.78,.84,1.]
    centers = np.array([base,mid.mean(0),pivot]+[pivot+(summit-pivot)*f for f in fractions])
    distances = np.r_[0,np.cumsum(np.linalg.norm(np.diff(centers,axis=0),axis=1))]
    ring_list = []
    for idx,(c,t) in enumerate(zip(centers,distances/distances[-1])):
        offsets = (1-t)*(start-base)/side(start)+t*(end-summit)/side(end)
        width = (1-t)*side(start)+t*side(end)
        if idx==2 or idx>=3 and fractions[idx-3] in (.32,.62,.78):
            width *= 1.045
        ring_list.append(c+offsets*width/side(offsets))
    ring_list[0],ring_list[-1] = start,end
    replacement = profile_strip(ring_list)
    before = np.concatenate([bark.reshape(-1,3,3),old])
    after = np.concatenate([np.delete(bark,[i,j],axis=0).reshape(-1,3,3),old[:48],old[60:],replacement])
    assert np.array_equal(ring_list[0],start) and np.array_equal(ring_list[-1],end)
    assert np.isclose(before[:,:,1].max(),after[:,:,1].max())
    data = dict(segment_indices=[i,j], start_y_m=float(base[1]-origin[1]),
                joint_y_m=float(pivot[1]-origin[1]),tip_y_m=float(summit[1]-origin[1]),
                widths_m=dict(start=float(side(start)),old_tip=float(side(head)),
                old_extension_base=float(side(old_base)),new_joint=float(side(ring_list[2])),tip=float(side(end))),
                triangles=[len(before),len(after)])
    if world:
        return old, np.asarray(ring_list, dtype='f4'), after, data
    return [p-origin for p in (before,after)], pivot-origin,data

def specimen(p, eye, target, size, vfov, name, config):
    cam = camera(eye,target,{**config,'size':size,'vfov':vfov},2)
    layer(cam,p.astype('f4'),np.full(len(p),9,'i2'))
    Image.fromarray(cam['col']).save(OUT/'images'/name)

def tree_rows(wood, tree, lo, hi):
    a,b = [i+(1398-(hi-lo) if i>=hi else 0) for i in tree['new']]
    indices = np.where(np.isin(wood[a:b,8], (8,9,10)))[0]+a
    assert len(indices)==24*len(tree['segments'])
    return indices

def vary(tree, xyz, factors, basin, geom):
    segments=tree['segments']
    pairs=[geom.rings(q) for q in xyz.reshape(-1,24,3)]
    original=np.array([r for r,_ in pairs])
    rings=original.copy()
    origin=np.array(tree['origin'])
    stem_gain,root_gain,reach,branch_gain=factors
    parents=[s['parent'] for s in segments]
    stems=[i for i,s in enumerate(segments) if s['part']=='stem']
    roots=[i for i,s in enumerate(segments) if s['part'] in ('collar','exposed_root')]
    main=[i for i,s in enumerate(segments) if s['part'] in ('scaffold','scaffold_elbow')]
    def metrics(rr):
        y=origin[1]+1.30
        idx=next(i for i in stems if rr[i,0,:,1].mean()<=y<=rr[i,1,:,1].mean())
        a,b=rr[idx].mean(axis=1)[:,1]
        w=(y-a)/(b-a)
        rootpoints=rr[roots].reshape(-1,3)[:,[0,2]]
        return dict(stem_1m30=float(side((1-w)*rr[idx,0]+w*rr[idx,1])),
                    max_root_reach=float(np.max(np.linalg.norm(rootpoints-origin[[0,2]],axis=1))),
                    scaffold_mid=float(np.median([side(rr[i].mean(0)) for i in main])))
    if tuple(factors)==(1,1,1,1):
        return xyz.copy(),[metrics(rings)]*2
    for i,s in enumerate(segments):
        factor=stem_gain if i in stems else root_gain if i in roots else branch_gain if i in main else 1.
        for k,r in enumerate(original[i]):
            center=r.mean(0)
            rings[i,k]=center+(r-center)*factor
            if i in stems:
                rings[i,k,:,1]=r[:,1]
            if i in roots:
                new=center.copy()
                new[[0,2]]=origin[[0,2]]+(center[[0,2]]-origin[[0,2]])*reach
                new[1]+=ground_height(basin,*new[[0,2]])-ground_height(basin,*center[[0,2]])
                rings[i,k]+=new-center
        if i in stems and parents[i] is None:
            rings[i,0]=geom.fit_ring(i,rings[i,0],basin['corners'],retract=True)[0]
        if i in roots and i not in parents:
            rings[i,1]=geom.fit_ring(i,rings[i,1],basin['corners'])[0]
    # Reuse exact welded vertices at continuations; seat lateral sockets in their parent.
    for i,p in enumerate(parents):
        if p is None and i in roots:
            p=min(stems,key=lambda k:abs(original[k,:,:,1].mean()-original[i,0,:,1].mean()))
        if p is None:
            continue
        perm=geom.match(original[p,1],original[i,0])
        if np.array_equal(original[p,1],original[i,0,perm]):
            rings[i,0,perm]=rings[p,1]
        else:
            rings[i,0]=geom.embed(rings[i,0],rings[p],original[p],rings[i,0].mean(0))[0]
    result=np.concatenate([r[geom.SIDES,m] for r,(_,m) in zip(rings,pairs)])
    return result,[metrics(original),metrics(rings)]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',required=True,type=Path)
    parser.add_argument('--geometry',required=True,type=Path)
    args=parser.parse_args()
    base=args.repo/'docs/progress/09.1-02/futaiwa'
    sys.path.insert(0,str(base/'joins-base/joins'))
    import repair as geom
    basin=dict(np.load(args.repo/'docs/progress/09.1-01/futaiwa/terrain/basin.npz'))
    trees=json.loads(np.load(base/'meadow/plants/source-inputs-delta.npz')['f4'].tobytes())['objects']
    interval=read(base/'foot/wood/model/interval.json')['replace_rows']
    hashes=read(base/'foot/photos/R/camera.json')['geo']['sha256']
    config=read(REVIEW/'source/scene.json')
    arrays={}
    for name in ('wood','leaves','grass','flowers','floor','shrubs','herbs'):
        a=np.load(args.geometry/(name+'.npy'),mmap_mode='r')
        assert hashlib.sha256(a).hexdigest()==hashes[name],name
        arrays[name]=a
    wood=arrays['wood']
    height=lambda x,z:ground_height(basin,x,z)
    info={'connections':{},'widths':{},'views':{}}
    for key in config['veterans']:
        tree=trees[key]
        idx=tree_rows(wood,tree,*interval)
        groups,joint,stats=repair_leader(tree,key,wood[idx],config,height,geom)
        info['connections'][key]=stats
        for view,axis in [('front',np.array([0.,0.,1.])),('oblique',np.array([.70710678,0.,.70710678]))]:
            for zoom in ('whole','detail'):
                target=np.array([0.,6.8,0.]) if zoom=='whole' else joint+np.array([0.,-.15,0.])
                dist=22.5 if zoom=='whole' else 3.5
                for label,p in zip(('before','after'),groups):
                    specimen(p,target+axis*dist,target,[442,550],46 if zoom=='whole' else 48,
                             f'{key}-{view}-{zoom}-{label}.png',config)
    varied=wood[:,:3].copy()
    variants=read(OUT/'source/widths.json')
    for key,factors in variants.items():
        tree=trees[key]
        idx=tree_rows(wood,tree,*interval)
        new,stats=vary(tree,wood[idx,:3],factors,basin,geom)
        varied[idx]=new
        info['widths'][key]=dict(height=tree['height'],openness=tree['openness'],before=stats[0],after=stats[1])
        for label,p in [('before',wood[idx,:3]),('after',new)]:
            specimen((p-tree['origin']).reshape(-1,3,3),[2.,3.6,10.8],[0.,3.6,0.],[470,500],46,
                     f'{key}-width-{label}.png',config)
    for view,(x,z,tx,ty,tz) in {'edge':(35.2,81.5,46.,72.,81.8)}.items():
        eye=[x,float(height(x,z))+1.62,z]
        target=[tx,ty,tz]
        info['views'][view]=dict(eye=eye,target=target,vfov=70)
        for label,xyz in [('before',wood[:,:3]),('after',varied)]:
            cam=camera(eye,target,{**config,'size':[1080,640]})
            layer(cam,*terrain(basin))
            for name in ('flowers','grass','floor','shrubs','herbs','wood','leaves'):
                a=arrays[name]
                pts=(xyz if name=='wood' else a[:,:3]).reshape(-1,3,3)
                mat=a[::3,8].astype('i2')
                if name in ('leaves','wood'):
                    mask=np.isin(mat,LEAF_IDS)
                    mat[mask]=swatch(mat[mask])
                layer(cam,pts,mat)
            anchors={}
            for key in variants:
                pos=np.array(trees[key]['origin'])+[0.,1.3,0.]
                vx,vy,vz=(pos-cam['eye'])@cam['basis']
                anchors[key]=[round(540+cam['focal']*vx/vz),round(320-cam['focal']*vy/vz)]
            info['views'][view]['chest_pixels']=anchors
            Image.fromarray(cam['col']).save(OUT/'images'/f'{view}-{label}.png')
    (OUT/'metrics.json').write_text(json.dumps(info,indent=2)+'\n',encoding='utf8')
if __name__=='__main__':
    main()
