"""A compact soil-penetrating shaft and three integral, bending, soil-hugging roots."""
import numpy as np
def nrm(x):return x/max(np.linalg.norm(x),1.e-12)
def body(top,source,seg,c,ground,clear):
    ctr=top[:,[0,2]].mean(0); n=24
    local=[];top_interp=[];cols=[]
    for j in range(4):
        for i in range(6):
            a=.5+.5*np.tan((i/6-.5)*np.pi/2)
            top_interp.append((1-a)*top[j]+a*top[(j+1)%4]);local.append((j,a));cols.append((1-a)*source[j,0,6]+a*source[j,5,6])
    top_interp=np.array(top_interp);cols=np.array([*cols,source[-1,5,6]])
    r=top_interp[:,[0,2]]-ctr;rad=np.linalg.norm(r,axis=1);unit=r/rad[:,None];ang=np.unwrap(np.arctan2(unit[:,1],unit[:,0]))
    axis=nrm(top[1,[0,2]]-top[0,[0,2]]);side=nrm(top[3,[0,2]]-top[0,[0,2]])
    octagon=.435/(abs(unit@axis)**3.2+abs(unit@side)**3.2)**(1/3.2)
    # All three original collar bearings are retained at their sockets. Two roots take different courses
    # around the downward-facing trunk, while the third stays close to the uphill supporting patch.
    starts=[235.,357.,108.];directions=[263.,354.,148.];radii=[1.10,.72,1.06]
    centers=[int(np.argmin(abs(np.angle(np.exp(1j*(ang-np.deg2rad(x))))))) for x in starts]
    half=[2,2,2]; targets=[4,4,4]
    rings=[];ringids=[];points=list(top);progress=[.20,.58,1.]
    for t in progress:
        ext=1-(1-t)**3
        radius=(1-ext)*rad+ext*octagon*(1-.12*t)
        xz=ctr+unit*radius[:,None]; soil=ground(c,xz[:,0],xz[:,1]); y=top_interp[:,1]+t*(np.minimum(soil-.044,top_interp[:,1]-.27)-top_interp[:,1]); 
        xyz=np.column_stack([xz[:,0],y,xz[:,1]])
        if t==1:
            for i in range(n):
                j=(i+1)%n;extra=clear(c,xyz[i],xyz[j])+.024
                if extra>0:xyz[[i,j],1]-=extra
        ringids.append(np.arange(len(points),len(points)+n));points.extend(xyz);rings.append(xyz)
    faces=[];uvs=[];labels=[];groups={}
    seam=float(source[0,0,7])
    uvLevels=[np.column_stack([np.r_[source[:,0,6],source[-1,5,6]],np.r_[source[:,0,7],source[-1,5,7]]])]
    for ring in rings:
        h=seam+(top_interp[:,1]-ring[:,1])/4
        uvLevels.append(np.column_stack([cols,np.r_[h,h[0]]]))
    def node(l,i):return (int(i%4) if l==0 else int(ringids[l-1][i%n]),uvLevels[l][i])
    def emit(a,b,c):
        faces.append([a[0],b[0],c[0]]);uvs.append([a[1],b[1],c[1]])
    def quad(a,b,c,d):
        def score(tris):
            normal=[]
            for tri in tris:
                u,v,w=(points[p[0]] for p in tri);normal.append(nrm(np.cross(v-u,w-u)))
            return normal[0]@normal[1]
        for t in max([[(a,b,c),(a,c,d)],[(a,b,d),(b,c,d)]],key=score):emit(*t)
    for j in range(4):
        for k in range(6):
            i=j*6+k
            if k==3:emit(node(1,i),node(0,j),node(0,j+1))
            emit(node(1,i),node(0,j if k<3 else j+1),node(1,i+1))
    groups['shaft_transition']=[0,len(faces)]
    removed={i%n for j,w in zip(centers,half) for i in range(j-w,j+w)}
    for l in [1,2]:
        a=len(faces)
        for i in range(n):
            if i in removed:continue
            quad(node(l+1,i),node(l,i),node(l,i+1),node(l+1,i+1))
        groups['compact_shaft_'+str(l)]=[a,len(faces)]
    roots=[]
    for root,(i,w,deg,radial) in enumerate(zip(centers,half,directions,radii)):
        k0=i-w;k1=i+w
        def ringnode(l,j):
            val=node(l,j%n);uv=val[1].copy()
            if j<0:uv[0]-=(cols[-1]-cols[0])
            if j>=n:uv[0]+=(cols[-1]-cols[0])
            return val[0],uv
        from_top=[ringnode(1,j) for j in range(k0,k1+1)]
        at_edge=[ringnode(2,k1)]
        from_bottom=[ringnode(3,j) for j in range(k1,k0-1,-1)]
        base=from_top+at_edge+from_bottom+[ringnode(2,k0)]
        # ring 12: 0..4 upper crown, 5 right cheek, 6..10 underside, 11 left cheek.
        face0=len(faces);ring0=np.array([v[0] for v in base],int);rows=[ring0]
        p0=np.mean(np.array([points[j] for j in [ring0[2],ring0[8]]]),axis=0)[[0,2]]
        origin=p0;end=ctr+radial*np.array([np.cos(np.deg2rad(deg)),np.sin(np.deg2rad(deg))])
        elbow=p0+unit[i]*np.linalg.norm(end-p0)*.46
        stem_old=source[0,0,7];u_center=float(base[2][1][0])
        baseuv=np.array([p[1] for p in base]);vcol=baseuv[:,1].copy()
        prevpoints=np.array([points[k] for k in ring0]);prev=base;spine=[np.mean(prevpoints[[2,8]],axis=0)]
        toe_xz=[];belly=[]
        # Constrained shoulders meet the upper trunk, then turn outward and lose thickness as they reach soil.
        for j,t in enumerate([.23,.51,.76,.91,1.0]):
            pos=(1-t)**2*origin+2*t*(1-t)*elbow+t*t*end;tangent=nrm(2*(1-t)*(elbow-origin)+2*t*(end-elbow))
            lateral=np.array([-tangent[1],tangent[0]])
            halfw=([.185,.133,.081,.033,.014] if root==0 else [.207,.160,.098,.054,.022] if root==2 else [.17,.132,.082,.047,.022])[j]
            height=([.365,.245,.140,.052,-.045] if root==0 else [.29,.20,.115,.048,-.045] if root==2 else [.23,.14,.071,.035,-.045])[j]
            width=np.array([-1,-.50,0,.50,1,1.02,.80,.40,0,-.40,-.80,-1.02])*halfw
            # The crest is high over the midline. Its low flanks expose two sloping shoulders.
            xz=pos+lateral[None,:]*width[:,None];gy=ground(c,xz[:,0],xz[:,1])
            crown=np.array([.16,.76,1.,.84,.20, -.0,0,0,0,0,0,-.0])
            y=gy+height*crown
            y[[5,11]]-=.031; y[6:11]-=.078
            if j==4:
                # Use a convex toe cross-section beneath a measured local tangent. In particular the
                # crest remains ABOVE its cheeks even when it is already under the soil.
                terrain_slope=(ground(c,*(pos+.045*lateral))-ground(c,*(pos-.045*lateral)))/.09
                offsets=np.array([-.050,-.031,-.025,-.031,-.050,-.069,-.094,-.104,-.108,-.104,-.094,-.069])
                y=ground(c,*pos)+terrain_slope*width+offsets
                y-=max(0.,np.max(y-gy)+.025)
            xyz=np.column_stack([xz[:,0],y,xz[:,1]])
            if j==4:
                for ix in range(12):
                    jx=(ix+1)%12;extra=clear(c,xyz[ix],xyz[jx])+.024
                    if extra>0:xyz[[ix,jx],1]-=extra
                # Cap is a warped, subsoil cross section. Avoid folding of the fan if all perimeter values are equal.
            # Bottom rail and lower cheeks must already meet the supporting soil along their length.
            for ix in range(5,11):
                extra=clear(c,xyz[ix],xyz[ix+1])+.018
                if extra>0:xyz[[ix,ix+1],1]-=extra
            for ix in range(5,12):
                prevrow=rows[-1];previouspoint=points[prevrow[ix]]
                # Only the belly (6...10) is a contact rail; lateral cheek closes the root cavity to its soil toe.
                if ix in range(6,11):
                    extra=clear(c,previouspoint,xyz[ix])+.012
                    if extra>0:xyz[ix,1]-=extra*2.20
            ids=np.arange(len(points),len(points)+12);points.extend(xyz);rows.append(ids);spine.append(xyz[2]);belly.extend([[int(ids[k]),int(ids[k+1])] for k in range(5,11)])
            vcol=vcol+np.linalg.norm(xyz-prevpoints,axis=1)/4
            # U is signed distance across each root. V counts the actual path length from its socket.
            # On the hidden underside, separate UV charts carry the wrapping grain without stretching the visible crest.
            us=u_center+width/4.0
            uv=np.column_stack([us,vcol])
            nodes=[(int(k),u) for k,u in zip(ids,uv)]
            for k in range(12):q=(k+1)%12;quad(prev[k],prev[q],nodes[q],nodes[k])
            prev=nodes;prevpoints=xyz;toe_xz=xz
        # Cross section is not necessarily convex in the vertical plane; join opposite top/bottom rows as paired strips.
        for k in range(4):quad(prev[k],prev[k+1],prev[9-k],prev[10-k])
        emit(prev[4],prev[5],prev[6]);emit(prev[0],prev[10],prev[11])
        groups[['downhill_root','uphill_root','contour_root'][root]]=[face0,len(faces)]
        roots.append(dict(old_segments=[3*root,3*root+1,3*root+2],old_buried_endpoint=seg[3*root+2]['end'],bearing_deg=starts[root],end_bearing_deg=deg,index=i,radial_reach_m=radial,rows=[r.tolist() for r in rows],spine=[p.tolist() for p in spine],toe_loop=rows[-1].tolist(),belly_edges=belly))
    faces=np.asarray(faces);xyz=np.array(points);p=xyz[faces];ns=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);ar=np.linalg.norm(ns,axis=1);assert ar.min()>1.e-12;ns/=ar[:,None]
    res=np.zeros((len(faces),3,15),'f');res[:,:,:3]=p;res[:,:,6:8]=uvs;res[:,:,8:]=source[0,0,8:];res[:,:,3:6]=ns[:,None,:]
    for i,f in enumerate(faces):
        for j,v in enumerate(f):
            if v<4:
                candidates=np.where((source[:,0,:3]==xyz[v]).all(1)|(source[:,5,:3]==xyz[v]).all(1))[0]
                neigh=source[candidates,0,3:6];new=neigh[np.argmax(neigh@ns[i])]
                if new@ns[i]>.70:res[i,j,3:6]=new
                continue
            near=np.flatnonzero(np.any(faces==v,axis=1)&(ns@ns[i]>np.cos(np.radians(42))))
            total=np.zeros(3)
            for q in near:
                at=np.flatnonzero(faces[q]==v)[0];e=nrm(p[q,(at+1)%3]-p[q,at]);g=nrm(p[q,(at+2)%3]-p[q,at]);total+=np.arccos(np.clip(e@g,-1,1))*ns[q]
            res[i,j,3:6]=nrm(total)
    return res.reshape(-1,15),xyz,faces,top,ringids,groups,roots,progress
