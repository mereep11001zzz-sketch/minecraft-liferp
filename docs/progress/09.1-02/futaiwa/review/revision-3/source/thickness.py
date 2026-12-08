"""Place intact A leaf groups on the inner portion of existing terminal branches."""
import numpy as np
from scipy.spatial import cKDTree

LEAF_IDS=(11,12,13,23,24,25)
def swatch(material):
    return (np.where(material<20,material-11,material-23)+220).astype('i2')

def inner_groups(wood, records, replacement, emit=None):
    lo,hi=replacement['replace_rows']
    shift=1398-(hi-lo)
    # Level 1 supplies the modest amount. Level 2 adds a second set of terminals.
    slots=[([],[]),([],[])]
    counts=[0,0]
    for name,tree in records.items():
        anchors=tree.get('anchors',[])
        if tree['kind']!='standing' or len(anchors)<3:
            continue
        a,b=tree['new']
        a+=shift if a>=hi else 0
        b+=shift if b>=hi else 0
        rows=wood[a:b]
        subset=rows[np.isin(rows[:,8],LEAF_IDS)]
        if not len(subset):continue
        q=subset[:,:3].reshape(-1,6,3)
        assert np.array_equal(q[:,0],q[:,3]) and np.array_equal(q[:,2],q[:,4])
        materials=subset[::6,8].astype(int)
        seats=np.array([v['p'] for v in anchors])
        owner=cKDTree(seats).query(q[:,[0,1,2,5]].mean(axis=1))[1]
        tree_y=(q[:,:,1].min(),q[:,:,1].max())
        seed=sum((i+1)*ord(c) for i,c in enumerate(name))
        for i,anchor in enumerate(anchors):
            phase=(i*7+seed)%5
            if phase==4:continue   # reserve a permanent open branch sector
            level=int(phase in (2,3))
            group=q[owner==i]
            if not len(group):continue
            branch=tree['segments'][anchor['parent']]
            start,end=np.array(branch['start']),np.array(branch['end'])
            sign=1 if (i+seed)%2 else -1
            seat=start+.52*(end-start)
            # Rigid rotation of the whole cluster, then inset about the same parent.
            turn=np.deg2rad(sign*(40+9*(i%3)))
            tilt=np.deg2rad(-sign*(24+6*(i%3)))
            axis=end-start
            bearing=np.arctan2(axis[2],axis[0])
            def yaw(t):
                c,s=np.cos(t),np.sin(t)
                return np.array([[c,0,-s],[0,1,0],[s,0,c]])
            ct,st=np.cos(tilt),np.sin(tilt)
            pitch=np.array([[ct,-st,0],[st,ct,0],[0,0,1]])
            rotation=yaw(turn+bearing)@pitch@yaw(-bearing)
            delta=(group-seats[i])@rotation.T
            scale=.95
            for limit,extent in ((tree_y[1]-seat[1],delta[:,:,1].max()),
                                  (seat[1]-tree_y[0],-delta[:,:,1].min())):
                if extent>0:scale=min(scale,limit/extent)
            if scale<.45:continue
            placed=(seat+scale*delta).astype('f4').reshape(-1,3,3)
            assert placed[:,:,1].min()>=tree_y[0]-.0001 and placed[:,:,1].max()<=tree_y[1]+.0001
            if emit is not None:
                emit(level, subset.reshape(-1,6,15)[owner==i].reshape(-1,15), placed, rotation)
                counts[level]+=1
                continue
            slots[level][0].append(placed)
            slots[level][1].append(np.repeat(swatch(materials[owner==i]),2))
            counts[level]+=1
    return ([] if emit is not None else [(np.concatenate(p),np.concatenate(m)) for p,m in slots]),counts
