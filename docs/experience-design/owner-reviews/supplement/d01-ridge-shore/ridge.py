"""Rephotograph the p23 ridge. The accepted support array is read-only."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import subprocess
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from coast_scene import HERE, DESIGN

REPO=DESIGN.parents[1]
BASE=REPO/'docs/progress/09.1-02/futaiwa'
BASIN=dict(np.load(REPO/'docs/progress/09.1-01/futaiwa/terrain/basin.npz'))
R=json.loads((HERE/'ridge-revision.json').read_text())
TREES=DESIGN/'review-sources/tree-revision'
O=np.array([76.5,77.9375,121.5])
W,H=960,540
sys.path.insert(0,str(BASE/'materials'))
import surfaces, form_palette, floor7, rock_style, ecology_floor, end_grain

def import_at(name,path):
    spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

def colors(plants):
    sheets=floor7.apply_atlas(form_palette.apply_atlas(ecology_floor.apply_atlas(surfaces.textures())))
    atlas=np.zeros((216,64,64,4),'u1');atlas[:len(sheets)]=sheets
    atlas[5]=rock_style.bedding_tile();atlas[30]=end_grain.end_grain()
    atlas[205:216]=np.load(plants/'plant-rgba.npy')
    return atlas

def terrain_height(x,z):
    x,z=np.asarray(x),np.asarray(z);i=np.clip(np.floor(x).astype(int),0,111);j=np.clip(np.floor(z).astype(int),0,127)
    u,v=x-i,z-j;h=BASIN['corners'][j,i]
    return np.where(u>=v,h[...,0]*(1-u)+h[...,1]*(u-v)+h[...,3]*v,h[...,0]*(1-v)+h[...,2]*(v-u)+h[...,3]*u)

def support(x,z):
    return max(terrain_height(x+dx,z+dz) for dx in (-.3,0,.3) for dz in (-.3,0,.3))

def rock_shells():
    chips=[]
    for x,z,length,width,lip,angle in R['veneers']:
        a=np.array([np.sin(angle),np.cos(angle)]);b=np.array([np.cos(angle),-np.sin(angle)])
        outline=[(-.54,-.30),(-.42,-.54),(.16,-.56),(.54,-.25),(.41,.38),(.01,.53),(-.56,.22)]
        top=[];under=[]
        center_y=terrain_height(x,z)
        for u,v in outline:
            xx,zz=np.array([x,z])+u*length*a+v*width*b;gy=terrain_height(xx,zz)
            top.append([xx,min(gy+lip*1.55,center_y+lip*(.43-.44*v+.55*u)),zz])
            under.append([xx+.12,gy-.14,zz+.04])
        for k in range(1,len(top)-1):chips.append([top[0],top[k],top[k+1]])
        for k in range(len(top)):
            kk=(k+1)%len(top);chips.extend([[top[k],top[kk],under[k]],[under[k],top[kk],under[kk]]])
    pts=np.array(chips)
    n=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0]);n/=np.linalg.norm(n,axis=1)[:,None];n=np.where(n[:,1,None]<-.6,-n,n)
    mesh=np.zeros((len(pts),3,15),'f');mesh[:,:,:3]=pts-O;mesh[:,:,3:6]=n[:,None,:]
    # Orthonormal texture frame; one metre always advances sixteen texels on the plane.
    tangent=np.cross(np.array([0,1,0]),n);tangent/=np.linalg.norm(tangent,axis=1)[:,None].clip(.001)
    bitangent=np.cross(n,tangent)
    mesh[:,:,6]=np.einsum('ijk,ik->ij',pts,tangent)/16
    mesh[:,:,7]=np.einsum('ijk,ik->ij',pts,bitangent)/16
    mesh[:,:,8]=5;mesh[:,:,9:12]=1.
    return mesh

def material_fields():
    h,w=128*16,112*16
    z,x=np.mgrid[0:h,0:w].astype('f');x=(x+.5)/16;z=(z+.5)/16
    def field(spacing,seed):
        rng=np.random.default_rng(seed); lattice=rng.random((int(129/spacing)+3,int(113/spacing)+3)).astype('f')
        return nd.map_coordinates(lattice,[z/spacing,x/spacing],order=1,mode='nearest')
    patch=field(1.6,803);small=field(.32,66)
    cell=(z.astype(int),x.astype(int)); m=BASIN['material'][cell].copy()
    # Pockets follow the varying toe of each outcrop, then feather into fine earth.
    bed=np.full_like(x,-12)
    for xx,zz,r in R['patches_xz_radius_m']:
        across=(x-xx)*.90+(z-zz)*.43;along=(z-zz)*.90-(x-xx)*.43
        d=np.sqrt((across/(r*.70))**2+(along/(r*1.43))**2)
        bed=np.maximum(bed,(1.-d)*r)
    bed+=1.16*(patch-.50)+.42*(small-.50)
    hollow=nd.gaussian_filter(BASIN['ground'][:128,:112],1.25)-BASIN['ground'][:128,:112]
    catch=nd.map_coordinates(hollow,[z-.5,x-.5],order=1,mode='nearest')
    # Cover is sparse near the convex spine. Away from it, the depositional
    # shoulders grow irregular mats; small gravel tongues stop below each lip.
    dry_cells=(BASIN['slope'][cell]>.65)&(BASIN['material'][cell]==3)
    lee=.45*(field(4.1,181)-.5)+1.13*(patch-.5)+.38*(small-.5)+.60*catch
    moisture=BASIN['moisture'][cell]
    # Root-J, path core, water, actual split edges retain their original registration.
    active=(x>62)&(x<90)&(z>102)&(z<128)&(BASIN['path_distance'][cell]>.72)&(BASIN['water_kind'][cell]==0)&(((x-76.5)**2+(z-121.5)**2)>1.85**2)
    activity=active&np.isin(m,[1,3,4,5,6,7])
    soil=np.float32(BASIN['material']==1)
    soil=nd.gaussian_filter(soil,1.15)
    grass=nd.map_coordinates(soil,[z-.5,x-.5],order=1,mode='nearest')+.66*(patch-.50)+.27*(small-.50)
    m[activity&(grass>.43)]=7;m[activity&(grass>.62)]=1
    m[activity&(grass<=.43)]=3
    m[activity&dry_cells&(lee>.09)&(moisture>.14)]=7
    m[activity&dry_cells&(lee>.32)&(moisture>.18)]=1
    m[activity&dry_cells&(lee<-.29)&(small>.48)]=4
    m[activity&(bed>-.36)&(bed<.02)&(small>.28)]=4
    m[activity&(bed>=.02)]=5
    return m

def backdrop(raw, name, ranges, foliage):
    tri=raw.reshape(-1,3,15)
    keep=((tri[:,0,0]-76.5)**2+(tri[:,0,2]-121.5)**2<49**2)
    for tree in ('T076-121','T061-094','T043-010','R049-038'):
        for a,b in ranges[tree].get(name,[]):keep[a:b]=False
    if name in ('wood','leaves'):
        # Keep complete quads through the filter. The original foliage modifier
        # needs both triangles per leaf; crop after applying it.
        chunks=[]
        for first,last in zip(np.r_[0,np.flatnonzero(np.diff(np.isin(tri[:,0,8],foliage.LEAF)))+1],np.r_[np.flatnonzero(np.diff(np.isin(tri[:,0,8],foliage.LEAF)))+1,len(tri)]):
            if int(tri[first,0,8]) in foliage.LEAF:
                k=keep[first:last].reshape(-1,2).all(1)
                if k.any():
                    t=tri[first:last].reshape(-1,2,3,15)[k].reshape(-1,15).copy()
                    t,_=foliage.edit(t);chunks.append(t.reshape(-1,3,15))
            else:chunks.append(tri[first:last][keep[first:last]])
        area=np.concatenate(chunks)
    else:area=tri[keep].copy()
    area[:,:,:3]-=O;area[:,:,6:8]/=4;area[:,:,12:]=0.
    return np.ascontiguousarray(area)

def main(accepted,plants,*,observe=None,shots=None):
    mfield=material_fields();chips=rock_shells();metrics={}
    with TemporaryDirectory() as temp:
        tmp=Path(temp)
        with ZipFile(TREES/'figure-source.zip') as src:
            for f in ('render.py','raster.cpp'):(tmp/f).write_bytes(src.read(f))
        with ZipFile(DESIGN/'phase-02-tree-source.zip') as src:
            ranges=json.loads(src.read('specimens/ranges-triangles.json'));(tmp/'foliage.py').write_bytes(src.read('revise_foliage.py'))
        subprocess.run(['c++','-std=c++17','-O3','-shared','-fPIC',str(tmp/'raster.cpp'),'-o',str(tmp/'raster.so')],check=True)
        atlas=colors(plants);np.save(tmp/'colors.npy',atlas)
        os.environ.update(TREE_MODELS=str(TREES),TREE_ATLAS=str(tmp/'colors.npy'))
        lib=import_at('ridge_reader',tmp/'render.py');foliage=import_at('folio_reader',tmp/'foliage.py')
        ground=lib.terrain('T076-121','world')
        common=[backdrop(np.load(accepted/(k+'.npy'),mmap_mode='r'),k,ranges,foliage) for k in ['floor','herbs','shrubs','wood','leaves','grass','flowers']]
        views = ((key, R[key]) for key in ('normal','far','detail')) if shots is None else shots
        for name,opt in views:
            x,z=opt['eye_xz'];eye=np.array([x,support(x,z)+1.62,z]);aim=np.array(opt['target']);cam=lib.makecam(eye-O,aim-O,opt['hfov'],W,H)
            sy,sx=np.mgrid[:H,:W];rays=cam[9:12]+((sx+.5-W*.5)/cam[12])[...,None]*cam[3:6]+((H*.5-sy-.5)/cam[12])[...,None]*cam[6:9]
            for revise,label in [(False,'before'),(True,'after')]:
                rgb=np.empty((H,W,3),'u1');mix=np.clip(rays[:,:,1]*1.4,0,1)[:,:,None];rgb[:]=np.array([198,219,220])*(1-mix)+np.array([117,170,198])*mix
                dep=np.zeros((H,W),'f');ids=np.full((H,W),-1,'i2')
                _,tex,_,_=lib.readmodel('T076-121')
                def draw(polys,textures=tex):
                    v=np.ascontiguousarray(polys,'f');lib.lib(v.ctypes.data,v.size//15,textures.ctypes.data,W,H,cam.ctypes.data,dep.ctypes.data,ids.ctypes.data,rgb.ctypes.data)
                draw(ground)
                if revise:
                    rr,cc=np.where((ids>=0)&(ids<=7));p=eye+rays[rr,cc]/dep[rr,cc,None]
                    ix=np.clip(p[:,0].astype(int),0,111);iz=np.clip(p[:,2].astype(int),0,127)
                    ix16=np.clip(np.floor(p[:,0]*16).astype(int),0,1791);iz16=np.clip(np.floor(p[:,2]*16).astype(int),0,2047)
                    mat=mfield[iz16,ix16].astype(int)
                    # A split rock riser is not reassigned to the soil texture above it.
                    top=np.abs(p[:,1]-terrain_height(p[:,0],p[:,2]))<.014
                    use=top&(p[:,0]>62)&(p[:,0]<90)&(p[:,2]>102)&(p[:,2]<128)
                    rr,cc,p,mat,ix,iz=rr[use],cc[use],p[use],mat[use],ix[use],iz[use]
                    h=BASIN['corners'][iz,ix]
                    lower=(p[:,0]-ix>=p[:,2]-iz)
                    dx=np.where(lower,h[:,1]-h[:,0],h[:,3]-h[:,2]);dz=np.where(lower,h[:,3]-h[:,1],h[:,2]-h[:,0])
                    normal=np.stack([-dx,np.ones_like(dx),-dz],axis=1);normal/=np.linalg.norm(normal,axis=1)[:,None]
                    # True slope length and across-slope length in an orthogonal surface frame.
                    ua=np.stack([np.ones_like(dx),dx,np.zeros_like(dx)],axis=1);ua/=np.linalg.norm(ua,axis=1)[:,None]
                    va=np.cross(ua,normal)
                    # Anchor to the local cell to avoid large texture shifts between normals.
                    rel=p-np.stack([ix,h[:,0],iz],axis=1)
                    u=(np.floor(np.sum(rel*ua,1)*16).astype(int)+16*ix)%64
                    v=(np.floor(np.sum(rel*va,1)*16).astype(int)+16*iz)%64
                    shade=.70+.34*np.maximum(0,normal@np.array([-.31,.79,-.41]))
                    rgb[rr,cc]=np.clip(atlas[mat,v,u,:3]*shade[:,None]*[1.032,1.017,.982],0,255)
                    draw(chips)
                for layer in common:draw(layer)
                for tree in ('T076-121','T061-094','T043-010','R049-038'):
                    a,t,_,_=lib.readmodel(tree);a=a.copy();a[:,:,:3]+=np.asarray(lib.MET[tree]['origin_m'])-O;draw(a,t)
                if observe is not None:
                    observe(name,label,rgb,dep,ids,rays,eye)
                if shots is None:
                    Image.fromarray(rgb).save(HERE/f'ridge-{name}-{label}.jpg',quality=93,subsampling=0)
            metrics[name]={'eye_m':eye.tolist(),'aim_m':aim.tolist(),'horizontal_FOV':opt['hfov'],'size':[W,H]}
    if shots is not None:
        return metrics
    metrics['source_corners_sha256']=hashlib.sha256(BASIN['corners']).hexdigest();metrics['visual_shell_triangles']=len(chips)
    metrics['support_changed_vertices']=0
    metrics['grass_flower_geometry_sha256']={n:hashlib.sha256(np.load(accepted/(n+'.npy'),mmap_mode='r')).hexdigest() for n in ('grass','flowers')}
    (HERE/'ridge-check.json').write_text(json.dumps(metrics,indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('accepted',type=Path);p.add_argument('plants',type=Path);a=p.parse_args();main(a.accepted,a.plants)
