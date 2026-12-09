"""Design specimens only: no mod/game code. Exact meshes, native pixels, protected inputs."""
from pathlib import Path
from io import BytesIO
import base64, hashlib, importlib.util, json, math, os, shutil, sys, uuid
import numpy as np
from scipy.ndimage import distance_transform_edt, binary_dilation
from scipy.spatial import cKDTree
from PIL import Image, ImageDraw

HERE=Path(__file__).resolve().parent
OUT=HERE.parent
REPO=OUT.parents[2]
WORK=Path(os.environ.get('P01_WORK', str(REPO/'build/design01-work')))
SOURCE=REPO/'docs/progress/09.1-01/futaiwa/terrain'
OLD=REPO/'docs/experience-design/owner-reviews/supplement/d01-blockbench'
VERSION='P01-R1-20261210'
ORIGIN=np.array([56.,60.,64.])
NAMES=['stone','dirt','coarse_dirt','dirt_path_top','grass_block_top','sand','gravel','podzol_top','mud','clay','basalt_side','basalt_top','tuff','andesite']
M={n:i for i,n in enumerate(NAMES)}
TILES=[]

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,a):Path(p).write_text(json.dumps(a,ensure_ascii=False,indent=2,default=lambda x:x.tolist() if hasattr(x,'tolist') else str(x))+'\n')
def uid(n):return str(uuid.uuid5(uuid.NAMESPACE_URL,VERSION+'/'+n))
def norm(a):a=np.asarray(a,float);return a/max(np.linalg.norm(a),1e-12)

def materials():
    (OUT/'materials/native16').mkdir(parents=True,exist_ok=True)
    (OUT/'materials/repeat256').mkdir(parents=True,exist_ok=True)
    records={}
    for n in NAMES:
        p=WORK/'minecraft-materials/tiles-256'/f'{n}.png'
        if not p.exists():p=OUT/'materials/repeat256'/f'{n}.png'
        im=Image.open(p).convert('RGBA');TILES.append(np.array(im))
        im.save(OUT/'materials/repeat256'/f'{n}.png')
        im.crop((0,0,16,16)).save(OUT/'materials/native16'/f'{n}.png')
        records[n]={'native16_sha256':sha(OUT/'materials/native16'/f'{n}.png'),'source':'Mojang/Microsoft Java 26.1.2 (pinned comparison source, not current-version claim)','tint':'#91BD59' if n=='grass_block_top' else None,'pixels_per_m':16,'repeat256_extent_m':[16,16]}
    save(OUT/'materials/provenance.json',{'version':VERSION,'source_manifest':'../../owner-reviews/supplement/d01-blockbench/materials/material-manifest.json','source_client_sha1':'4e618f09a0c649dde3fdf829df443ce0b8831e65','new_resolution':False,'records':records,'status':'comparison materials; accepted material-family sources unchanged'})

class Mesh:
    def __init__(self,name,role):self.name=name;self.role=role;self.v=[];self.f=[];self.lookup={}
    def face(self,p,tx,uv=None):
        p=np.asarray(p,float)
        if uv is None and max(np.linalg.norm(p[(i+1)%len(p)]-p[i]) for i in range(len(p)))>12:
            # Keep UVs within the embedded 16m repeat sheet; preserve physical planes.
            if len(p)>3:
                for i in range(1,len(p)-1):self.face(p[[0,i,i+1]],tx)
            else:
                j=int(np.argmax([np.linalg.norm(p[(i+1)%3]-p[i]) for i in range(3)]));k=(j+1)%3;l=(j+2)%3;mid=(p[j]+p[k])/2
                self.face([p[j],mid,p[l]],tx);self.face([mid,p[k],p[l]],tx)
            return
        n=norm(np.cross(p[1]-p[0],p[-1]-p[0]))
        if np.linalg.norm(n)<.1:return
        if uv is None:
            t=norm(np.array([1.,0,0])-n*n[0]) if abs(n[1])>.55 else norm(np.cross([0,1,0],n))
            v=norm(np.cross(n,t));uv=np.stack([p@t,p@v],-1)*16
            uv-=np.floor(uv.min(0)/16)*16
        ids=[]
        for q in p:
            key=tuple(np.round(q,8))
            if key not in self.lookup:self.lookup[key]=len(self.v);self.v.append(key)
            ids.append(self.lookup[key])
        self.f.append((ids,np.asarray(uv),tx))
    def export(self,origin):
        return {'name':self.name,'type':'mesh','uuid':uid(self.name),'origin':[0,0,0],'rotation':[0,0,0],'export':True,'visibility':True,'shading':'flat','locked':False,'vertices':{str(i):np.round((np.array(p)-origin)*16,7).tolist() for i,p in enumerate(self.v)},'faces':{str(i):{'vertices':[str(k) for k in ids],'uv':{str(k):np.round(uv[j],7).tolist() for j,k in enumerate(ids)},'texture':tx} for i,(ids,uv,tx) in enumerate(self.f)},'liferp_design':{'role':self.role,'version':VERSION}}

def rect_body(name,x0,x1,z0,z1,y0,top,tx,side=None):
    """Closed body with subdivided planes; subdivision changes neither silhouette nor normals."""
    b=Mesh(name,'thick structural volume')
    topf=top if callable(top) else lambda x,z:top
    nx=max(1,math.ceil((x1-x0)/4));nz=max(1,math.ceil((z1-z0)/4))
    xs=np.linspace(x0,x1,nx+1);zs=np.linspace(z0,z1,nz+1)
    for za,zb in zip(zs,zs[1:]):
      for xa,xb in zip(xs,xs[1:]):
        b.face([[xa,topf(xa,za),za],[xa,topf(xa,zb),zb],[xb,topf(xb,zb),zb]],tx)
        b.face([[xa,topf(xa,za),za],[xb,topf(xb,zb),zb],[xb,topf(xb,za),za]],tx)
        b.face([[xa,y0,za],[xb,y0,za],[xb,y0,zb],[xa,y0,zb]],side or tx)
    for a,bx in zip(xs,xs[1:]):
      b.face([[a,y0,z0],[a,topf(a,z0),z0],[bx,topf(bx,z0),z0],[bx,y0,z0]],side or tx)
      b.face([[bx,y0,z1],[bx,topf(bx,z1),z1],[a,topf(a,z1),z1],[a,y0,z1]],side or tx)
    for a,bz in zip(zs,zs[1:]):
      b.face([[x0,y0,bz],[x0,topf(x0,bz),bz],[x0,topf(x0,a),a],[x0,y0,a]],side or tx)
      b.face([[x1,y0,a],[x1,topf(x1,a),a],[x1,topf(x1,bz),bz],[x1,y0,bz]],side or tx)
    return b

def export(name,bodies,origin=ORIGIN,extra=None):
    textures=[]
    for i,pixels in enumerate(TILES):
        bio=BytesIO();Image.fromarray(pixels).save(bio,format='PNG',optimize=True)
        textures.append({'name':NAMES[i]+'.png','id':str(i),'uuid':uid('texture/'+NAMES[i]),'width':256,'height':256,'uv_width':256,'uv_height':256,'render_mode':'default','render_sides':'double','wrap_mode':'repeat','visible':True,'internal':True,'saved':False,'source':'data:image/png;base64,'+base64.b64encode(bio.getvalue()).decode()})
    elements=[b.export(origin) for b in bodies if b.f]
    d={'meta':{'format_version':'4.10','model_format':'free','box_uv':False},'name':name+' '+VERSION,'resolution':{'width':256,'height':256},'elements':elements,'outliner':[e['uuid'] for e in elements],'textures':textures,'unhandled_root_fields':{'version':VERSION,'world_origin_m':origin.tolist(),'blockbench_units_per_metre':16,'pixels_per_metre':16,'status':'design candidate; adoption pending; Minecraft not tested',**(extra or {})}}
    p=OUT/'models'/f'{name}.bbmodel';p.write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n')
    return {'path':str(p.relative_to(OUT)),'sha256':sha(p),'elements':len(elements),'faces':sum(len(e['faces'])for e in elements),'vertices':sum(len(e['vertices'])for e in elements),'texture_count':len(textures)}

def accepted_at(c,x,z):
    ix=np.clip(np.floor(x).astype(int),0,111);iz=np.clip(np.floor(z).astype(int),0,127)
    u=np.clip(x-ix,0,1);v=np.clip(z-iz,0,1);a=c[iz,ix]
    return np.where(u>=v,a[...,0]*(1-u)+a[...,1]*(u-v)+a[...,3]*v,a[...,0]*(1-v)+a[...,2]*(v-u)+a[...,3]*u)

def protection():
    b=dict(np.load(SOURCE/'basin.npz'));route=np.genfromtxt(SOURCE/'route.csv',delimiter=',',names=True)
    cells=np.zeros((128,112),bool);r=np.c_[route['x'],route['z']]
    z,x=np.mgrid[:128,:112];rd=cKDTree(r).query(np.c_[x.ravel()+.5,z.ravel()+.5])[0].reshape(cells.shape)
    cells|=rd<2.1
    p=np.load(WORK/'adopted-meadow/plants.npz');plants=np.concatenate([p['grass'][:,:2],p['flowers'][:,:2]])
    for dx in [-.5,0,.5]:
      for dz in [-.5,0,.5]:
        ix=np.clip(np.floor(plants[:,0]+dx).astype(int),0,111);iz=np.clip(np.floor(plants[:,1]+dz).astype(int),0,127);cells[iz,ix]=True
    j=(np.hypot(x+.5-76.5,z+.5-121.5)<5.0);cells|=j
    wet=b['water_kind']>0;cells|=binary_dilation(wet,iterations=1)
    cells[(x>=64)&(x<=69)&(z>=84)&(z<=88)]=True
    return b,route,plants,cells,rd

def new_futaiwa(b,protected,rd):
    """A complete rebuilt surface field. Every unprotected cell is explicitly regenerated.

    Rock bodies are cut into this field, not placed over an old visible hill.
    Soil slopes are continuous facets with broad changes of direction; no regular stairs.
    """
    z,x=np.mgrid[:129,:113].astype(float)
    # Asymmetric drainage sections, separate long west spur and east divide.
    valley=63+4*np.sin((z-20)/31)
    bottom=72-.105*z
    west=bottom+np.maximum(0,valley-x)*.48
    east=bottom+np.maximum(0,x-valley)*.73
    field=np.maximum(west,east)
    field+=2.8*np.exp(-((x-27)/18)**2)*np.maximum(0,1-np.abs(z-47)/45)
    field-=2.3*np.exp(-((z-79)/12)**2)*np.maximum(0,1-np.abs(x-37)/25)
    field-=3.5*np.exp(-((z-23)/15)**2)*np.maximum(0,1-np.abs(x-57)/15)
    # Exact preserved contacts with broad ties to the newly named slope bodies.
    vertex_protect=np.zeros((129,113),bool)
    for dz,dx in [(0,0),(0,1),(1,0),(1,1)]:vertex_protect[dz:128+dz,dx:112+dx]|=protected
    dist=distance_transform_edt(~vertex_protect)
    w=np.clip(dist/10,0,1);w=w*w*(3-2*w);old=b['ground']
    # An anchored landscape cannot be pulled dozens of metres from adopted C.
    # Rebuild the free shoulder across its whole area, while limiting displacement
    # near this inherited trial basin. Separate sites have no such inherited anchors.
    offset=np.clip(field-old,-3.5,3.5)
    field=old+offset*w
    corners=np.stack([field[:-1,:-1],field[:-1,1:],field[1:,:-1],field[1:,1:]],-1)
    corners[protected]=b['corners'][protected]
    mat=np.full((128,112),M['grass_block_top']);mat[rd<1.05]=M['dirt_path_top']
    zc,xc=np.mgrid[:128,:112].astype(float);zc+=.5;xc+=.5
    slope=np.ptp(corners,axis=-1)
    mat[(slope>.85)]=M['coarse_dirt'];mat[(slope>1.6)]=M['stone']
    mat[(np.abs(zc-79)<6)&(xc>28)&(xc<55)]=M['dirt']
    oldmap=np.array([M['dirt'],M['grass_block_top'],M['dirt_path_top'],M['coarse_dirt'],M['gravel'],M['stone'],M['mud'],M['grass_block_top']])
    mat[protected]=oldmap[b['material'][protected]]
    # Named exposed beds with irregular extents; these REPLACE substrate cells.
    # Vary block run lengths, layer thickness and fracture positions deliberately.
    beds=[('east-crown',91,107,26,37,94.,.20,-.07),('east-upper-ledge',85,104,44,50,91.,.24,-.10),('east-middle-ledge',78,99,55,62,85.8,.22,-.08),('east-toe',73,87,67,73,78.4,.12,-.04),('west-rock-nose',40,48,59,68,79.1,-.12,-.13),('north-notch',69,77,25,31,82.5,.16,-.08)]
    regions=[]
    for name,x0,x1,z0,z1,h,sx,sz in beds:
      region=(xc>=x0)&(xc<x1)&(zc>=z0)&(zc<z1)&(~protected)
      # Cuboidal breaks in the silhouette follow joints, not a stepped smooth curve.
      region&=~(((xc>x1-3)&(zc>z1-2))|((xc<x0+2)&(zc<z0+2)))
      for k,(dx,dz) in enumerate([(0,0),(1,0),(0,1),(1,1)]):
        yy=h+sx*(xc-.5+dx-(x0+x1)/2)+sz*(zc-.5+dz-(z0+z1)/2)
        # Bedding face is at most a few metres proud of its rebuilt receiving slope.
        # Do not manufacture isolated 10m walls at the trial basin's protected edge.
        yy=np.minimum(yy,corners[:,:,k]+2.25)
        yy=np.maximum(yy,corners[:,:,k]+.375)
        # One fracture slot of physically recessed depth, no painted dark line.
        joint=(xc>x0+int((x1-x0)*.57))&(xc<x0+int((x1-x0)*.57)+1)
        yy=np.where(joint,yy-.625,yy)
        corners[:,:,k]=np.where(region,yy,corners[:,:,k])
      mat[region]=M['stone'] if 'east' in name else M['andesite']
      # Real dirt-filled depression: the rock upper face is removed in this region.
      pocket=region&(xc>x0+4)&(xc<x1-3)&(zc<z0+2+np.where(xc<(x0+x1)/2,1,0))
      corners[pocket]-=.3125;mat[pocket]=M['dirt']
      regions.append({'name':name,'rect_m':[x0,z0,x1,z1],'rock_cells':int(region.sum()),'soil_recess_cells':int(pocket.sum()),'surface_recess_m':.3125,'reference':'R02-Arctic / R04-Oboke'})
    # Talus and mantle boundaries are non-periodic spatial bodies.
    return corners,mat,regions

def terrain_bodies(name,corners,mat,protected=None,base=48.):
    groups={};nz,nx=mat.shape
    def group(n,role):
        if n not in groups:groups[n]=Mesh(name+'--'+n,role)
        return groups[n]
    for z in range(nz):
      for x in range(nx):
        c=corners[z,x];tx=int(mat[z,x]);kind='retained-contact' if protected is not None and protected[z,x] else 'rebuilt-ground'
        nameg=kind+'--'+NAMES[tx]
        mesh=group(nameg,kind)
        p=[[x,c[0],z],[x+1,c[1],z],[x,c[2],z+1],[x+1,c[3],z+1]]
        top_tx=tx
        # Pixel selection only where material causes a permeable contact. Rock edges
        # stay structural and hard; trampling/soil edges get unequal grass tongues.
        if tx in [M['grass_block_top'],M['coarse_dirt'],M['dirt_path_top'],M['dirt']]:
            neighbors=[int(mat[max(0,z-1),x]),int(mat[z,min(nx-1,x+1)]),int(mat[min(nz-1,z+1),x]),int(mat[z,max(0,x-1)])]
            transition=[q if q!=tx and q in [M['grass_block_top'],M['coarse_dirt'],M['dirt_path_top'],M['dirt']] else tx for q in neighbors]
            if any(q!=tx for q in transition):
                nm='edge-'+str(tx)+'-'+('-'.join(map(str,transition)))
                if nm not in M:
                    px=TILES[tx][:16,:16].copy()
                    for edge,q in enumerate(transition):
                        if q==tx:continue
                        other=TILES[q][:16,:16]
                        for k in range(16):
                            width=[2,2,4,4,1,1,3,3,3,1,2,2,4,4,2,2][(k+edge*3)%16]
                            for j in range(width):
                                row,col=[(j,k),(k,15-j),(15-j,k),(k,j)][edge];px[row,col]=other[row,col]
                    M[nm]=len(NAMES);NAMES.append(nm);TILES.append(np.tile(px,(16,16,1)))
                    Image.fromarray(px).save(OUT/'materials/native16'/f'{nm}.png')
                top_tx=M[nm]
        for ids in [(0,2,3),(0,3,1)]:mesh.face([p[i] for i in ids],top_tx)
        walltx=M['dirt'] if tx in [M['grass_block_top'],M['dirt_path_top'],M['coarse_dirt']] else tx
        wall=group('exposed-sides--'+NAMES[walltx],'physical exposed thickness, no duplicate contact skins')
        # Draw each neighbour discontinuity exactly once, owned by its upper material.
        if x<nx-1:
          d=corners[z,x+1];a=np.array([c[1],c[3]]);b=np.array([d[0],d[2]])
          if name=='futaiwa' and x==77 and z in (59,60):
            b=b-.5  # The missing upper strip is sealed by the joined projecting shelf.
          if np.max(np.abs(a-b))>1e-8:
            wt=walltx if a.mean()>b.mean() else int(mat[z,x+1])
            for ids in [(0,1,2),(0,2,3)]:
              q=[[x+1,a[0],z],[x+1,a[1],z+1],[x+1,b[1],z+1],[x+1,b[0],z]]
              wall.face([q[i]for i in ids],wt)
        if z<nz-1:
          d=corners[z+1,x];a=np.array([c[2],c[3]]);b=np.array([d[0],d[1]])
          if np.max(np.abs(a-b))>1e-8:
            wt=walltx if a.mean()>b.mean() else int(mat[z+1,x])
            for ids in [(0,1,2),(0,2,3)]:
              q=[[x,a[0],z+1],[x,b[0],z+1],[x+1,b[1],z+1],[x+1,a[1],z+1]]
              wall.face([q[i]for i in ids],wt)
        if x==0:wall.face([[x,base,z],[x,base,z+1],p[2],p[0]],walltx)
        if x==nx-1:wall.face([p[1],p[3],[x+1,base,z+1],[x+1,base,z]],walltx)
        if z==0:wall.face([p[0],p[1],[x+1,base,z],[x,base,z]],walltx)
        if z==nz-1:wall.face([[x,base,z+1],[x+1,base,z+1],p[3],p[2]],walltx)
    return list(groups.values())

def shelf_and_talus(c):
    shelf=Mesh('futaiwa--east-middle-projecting-shelf','joined real overhang: 0.75m projection, 0.50m thickness')
    for z in [59,60]:
        ys=[c[z,78,0],c[z,78,2]]
        top=np.array([[77.25,ys[0]-.15,z],[77.25,ys[1]-.15,z+1],[78,ys[1],z+1],[78,ys[0],z]])
        low=top.copy();low[:,1]-=.5
        shelf.face(top[[0,1,2]],M['stone']);shelf.face(top[[0,2,3]],M['stone'])
        shelf.face(low[[3,2,1,0]],M['stone']);shelf.face([low[0],low[1],top[1],top[0]],M['stone'])
        if z==59:shelf.face([low[3],low[0],top[0],top[3]],M['stone'])
        if z==60:shelf.face([low[1],low[2],top[2],top[1]],M['stone'])
    bodies=[shelf]
    for i,(x,z,w,l,h) in enumerate([(74.2,63.4,.75,.5,.5),(73.1,64.6,.5,.75,.375),(75.5,64.8,1.0,.75,.625),(72.4,65.6,.375,.5,.25),(74.8,66.1,.5,.375,.25)]):
        corners=[accepted_at(c,np.array(x+dx),np.array(z+dz)) for dx,dz in [(0,0),(w,0),(0,l),(w,l)]]
        base=float(min(corners))-.125;top=float(max(corners))+h
        bodies.append(rect_body(f'futaiwa--detached-talus-{i+1}',x,x+w,z,z+l,base,top,M['andesite']))
    return bodies

def cross_site(site):
    zw,xw=np.mgrid[:129,:113].astype(float)
    z,x=zw*48/128,xw*64/112
    if site=='estuary':
        # Unconfined low estuary: silt berm and two different deposition lobes.
        channel=30+6*np.sin(z/13)
        h=60.05+.035*z+np.minimum(np.abs(x-channel),18)*.075
        h-=1.5*np.exp(-((x-channel)/4.6)**2)
        h+=.65*np.maximum(0,1-np.abs(x-16)/11)*np.maximum(0,1-np.abs(z-23)/19)
        c=np.stack([h[:-1,:-1],h[:-1,1:],h[1:,:-1],h[1:,1:]],-1)
        zm,xm=np.mgrid[:128,:112].astype(float);zm=zm*48/128;xm=xm*64/112;m=np.full((128,112),M['mud']);m[xm>36]=M['sand'];m[xm<14]=M['coarse_dirt'];m[(xm>19)&(xm<26)&(zm>26)&(zm<39)]=M['gravel']
        extra=[]
    elif site=='coast':
        # Low beach wedge along a hard fractured headland; no canyon geometry reuse.
        h=59.4+z*.11+np.maximum(0,x-39)*.24
        h+=.5*np.maximum(0,1-np.abs(z-36)/9)
        c=np.stack([h[:-1,:-1],h[:-1,1:],h[1:,:-1],h[1:,1:]],-1)
        zm,xm=np.mgrid[:128,:112].astype(float);zm=zm*48/128;xm=xm*64/112;m=np.full((128,112),M['sand']);m[xm>43]=M['stone'];m[(xm>36)&(zm>24)]=M['gravel']
        extra=[rect_body('coast--jointed-headland',43,61,18,41,58,lambda x,z:66.5+.08*(x-43),M['andesite']),rect_body('coast--lower-rock-platform',36,47,15,27,58,62.1,M['stone']),rect_body('coast--detached-block',31,34,22,26,59,62.6,M['andesite']),rect_body('coast--outer-stump',48,54,6,14,57,63,M['stone'])]
        # Remove hidden soil top under the rocks in final terrain collection below.
    else:
        # Solid volcanic lobes and collapse trench. No flowing lava, emissive texture or heat.
        h=62+.09*z+.045*x
        h+=3.2*np.maximum(0,1-np.abs(x-16)/10)
        h-=2.2*np.maximum(0,1-np.abs(x-37)/5)
        c=np.stack([h[:-1,:-1],h[:-1,1:],h[1:,:-1],h[1:,1:]],-1)
        zm,xm=np.mgrid[:128,:112].astype(float);zm=zm*48/128;xm=xm*64/112;m=np.full((128,112),M['basalt_top']);m[(xm>31)&(xm<42)]=M['tuff'];m[(zm>31)&(xm<29)]=M['gravel']
        extra=[]
        for i,(x0,x1,z0,z1,y) in enumerate([(5,18,5,17,67),(11,24,19,28,68.6),(22,31,5,13,66.8),(43,52,17,35,69.0),(47,61,37,45,70.0)]):
            extra.append(rect_body(f'volcano--old-solid-lobe-{i+1}',x0,x1,z0,z1,59,y,M['basalt_top'],M['basalt_side']))
    # Conform the whole surface to each structural body; remove the old covered tops.
    for body in extra:
      vv=np.array(body.v);xa,za=vv[:,[0,2]].min(0);xb,zb=vv[:,[0,2]].max(0)
      xa,xb,za,zb=xa*112/64,xb*112/64,za*128/48,zb*128/48
      region=(xm*112/64>=xa)&(xm*112/64<xb)&(zm*128/48>=za)&(zm*128/48<zb)
      top_y=vv[:,1].max();c[region]=top_y;m[region]=M['basalt_top'] if site=='volcano' else M['stone']
    bodies=terrain_bodies(site,c,m,base=56.)
    np.savez_compressed(OUT/'models'/f'{site}-surface.npz',corners=c,material=m)
    return bodies

def boundary_specimens():
    # Thick rock with a cut-out rectangular receiving pocket. No rock/soil volume overlap.
    b=[]
    b.append(rect_body('boundary--rock-base',0,6,0,5,0,1.25,M['stone']))
    for name,x0,x1,z0,z1 in [('back',0,6,3.25,5),('left',0,1.5,0,3.25),('right',4.25,6,0,3.25)]:
        b.append(rect_body('boundary--rock-'+name,x0,x1,z0,z1,1.25,1.875,M['stone']))
    b.append(rect_body('boundary--soil-in-cut-recess',1.5,4.25,0,3.25,1.25,1.625,M['dirt']))
    b.append(rect_body('boundary--soil-shoulder',6.75,13,0,5,0,lambda x,z:1.5+.05*z,M['grass_block_top'],M['dirt']))
    # Three local pixel-select masks reuse exact pixels; the mesh is the support surface.
    for name,maskid in [('grass_soil_pocket','grass_into_soil_pocket'),('rock_soil_hard','exposed_rock_hard_edge'),('path_trampling','trampling_grass_clusters')]:
        maskfile=WORK/'minecraft-materials/tiles-256'/f'{name}.png'
        if not maskfile.exists():maskfile=OUT/'materials/repeat256'/f'{name}.png'
        maskim=Image.open(maskfile).convert('RGBA');maskim.save(OUT/'materials/repeat256'/f'{name}.png')
        TILES.append(np.array(maskim));NAMES.append(name);M[name]=len(NAMES)-1
    slope=b[-1]
    slope.f=[(ids,uv+np.array([75,60]) if tx==M['grass_block_top'] else uv,M['grass_soil_pocket'] if tx==M['grass_block_top'] else tx) for ids,uv,tx in slope.f]
    path=rect_body('boundary--trampled-path',13.75,20,0,5,0,1.5,M['grass_block_top'],M['dirt'])
    path.f=[(ids,uv+np.array([75,60]) if tx==M['grass_block_top'] else uv,M['path_trampling'] if tx==M['grass_block_top'] else tx) for ids,uv,tx in path.f]
    b.append(path)
    return b

def main():
    sys.modules['build_models']=sys.modules[__name__]
    import build_futaiwa
    materials();b,route,plants,protected,rd=protection()
    c,m,regions=build_futaiwa.new_futaiwa(b,protected,rd)
    np.savez_compressed(OUT/'models/futaiwa-surface.npz',corners=c,material=m,protected=protected,path_distance=rd)
    records=[]
    records.append(export('futaiwa-r1',build_futaiwa.build_bodies(c,m,protected)+shelf_and_talus(c),extra={'protected_contact_cells':int(protected.sum()),'domain_m':[112,128],'source_basin_sha256':sha(SOURCE/'basin.npz')}))
    # Importers share this module's material table even when run as __main__.
    sys.modules['build_models']=sys.modules[__name__]
    import build_sites
    for site in ['estuary','coast','volcano']:
        records.append(export(site+'-r1',build_sites.build(site),origin=ORIGIN))
        shutil.copyfile(OUT/'models'/f'{site}-v2-surface.npz',OUT/'models'/f'{site}-surface.npz')
    records.append(export('boundary-r1',boundary_specimens(),origin=np.zeros(3)))
    # Exact restoration checks compare every protected corner and every plant anchor.
    diff=c-b['corners'];anchor_error=accepted_at(c,plants[:,0],plants[:,1])-accepted_at(b['corners'],plants[:,0],plants[:,1])
    rerr=accepted_at(c,route['x'],route['z'])-accepted_at(b['corners'],route['x'],route['z'])
    check={'version':VERSION,'source_commit':'e7d6e2ca154af10762dc82b4fcd7cf627dbe97a9','source_basin_sha256':sha(SOURCE/'basin.npz'),'source_route_sha256':sha(SOURCE/'route.csv'),'route_points':len(route),'route_length_m':float(route['s'][-1]),'protected_cells':int(protected.sum()),'regenerated_other_cells':int((~protected).sum()),'changed_cells':int((np.max(np.abs(diff),axis=-1)>1e-7).sum()),'max_protected_corner_error_m':float(np.max(np.abs(diff[protected]))),'plant_anchors':len(plants),'max_C_contact_change_m':float(np.max(np.abs(anchor_error))),'max_route_center_change_m':float(np.max(np.abs(rerr))),'support_square_m':.6,'route_support_note':'Entire cells across >2.1m corridor retained, therefore all overlapping 0.60m support triangles unchanged. Route support solver readback also required.','J_retained_disc_radius_m':5.,'regions':regions,'in_game':False,'adoption':'pending'}
    assert check['max_protected_corner_error_m']==0 and check['max_C_contact_change_m']==0 and check['max_route_center_change_m']==0
    save(OUT/'geometry-check.json',check);save(OUT/'model-manifest.json',{'version':VERSION,'models':records,'sources':{'builder_sha256':sha(__file__)},'Blockbench_UI':'unverified: web editor could not start (WebGL context error)','Minecraft':'not run'})
    print(json.dumps(check,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
