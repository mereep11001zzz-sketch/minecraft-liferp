"""Reproducible full-frame comparisons from versioned terrain and Blockbench models."""
from pathlib import Path
from functools import lru_cache
from io import BytesIO
from zipfile import ZipFile
import argparse
import base64
import ctypes
import hashlib
import importlib.util
import json
import math
import os
import subprocess
import sys
import time
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
DESIGN = HERE.parents[3]
REPO = DESIGN.parents[1]
SOURCE = DESIGN/'review-sources/tree-revision'
BASIN_PATH = REPO/'docs/progress/09.1-01/futaiwa/terrain/basin.npz'
SOURCE_MATERIALS = REPO/'docs/progress/09.1-02/futaiwa/materials'
sys.path.insert(0, str(SOURCE_MATERIALS))
sys.path.insert(0, str(WORK/'terrain'))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent/'d01-ridge-shore'))
import surfaces, form_palette, floor7, rock_style, ecology_floor, end_grain
import archived_foliage

def norm(value):
    value = np.asarray(value, dtype=float)
    return value / np.maximum(1.e-10, np.linalg.norm(value, axis=-1, keepdims=True))

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def save_json(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2, default=lambda value: value.tolist() if hasattr(value,'tolist') else str(value))+'\n')

class Studio:
    def __init__(self, inputs):
        self.inputs = Path(inputs)
        self.source_hashes={str(p.relative_to(WORK)):sha(p) for p in [WORK/'terrain/landforms.py',WORK/'terrain/landform-inputs.json',HERE/'raster.cpp',HERE/'render.py']}
        self.land = load_module('landforms', WORK/'terrain/landforms.py')
        self.basin = dict(np.load(BASIN_PATH))
        self.ridge = load_module('old_ridge', HERE.parent.parent/'d01-ridge-shore/ridge.py')
        original = floor7.apply_atlas(form_palette.apply_atlas(ecology_floor.apply_atlas(surfaces.textures())))
        native = np.zeros((216,64,64,4),dtype=np.uint8)
        native[:len(original)] = original
        native[5] = rock_style.bedding_tile()
        native[30] = end_grain.end_grain()
        native[205:216] = np.load(self.inputs/'plants/plant-rgba.npy')
        self.tiles = list(np.tile(native,(1,4,4,1)))
        self.models = {}
        self.scenes = {}
        self.scene_records = {}
        self.last_sizes = []
        self.base_texture_count = len(self.tiles)
        self.registered = json.loads((SOURCE/'specimens.json').read_text())
        with ZipFile(DESIGN/'phase-02-tree-source.zip') as archive:
            self.tree_ranges = json.loads(archive.read('specimens/ranges-triangles.json'))
        libpath = self.inputs/f'raster-{sha(HERE/"raster.cpp")[:16]}.so'
        if not libpath.exists():
            temporary=libpath.with_suffix(f'.{os.getpid()}.tmp')
            subprocess.run(['c++','-O3','-std=c++17','-shared','-fPIC',str(HERE/'raster.cpp'),'-o',str(temporary)],check=True)
            os.replace(temporary,libpath)
        self.lib = ctypes.CDLL(str(libpath)).draw
        pointer = ctypes.c_void_p
        self.lib.argtypes = [pointer, ctypes.c_int, pointer, ctypes.c_int, ctypes.c_int,
                            pointer,pointer,pointer,pointer,ctypes.c_int,pointer]
        self.old_mfield=np.ascontiguousarray(self.ridge.material_fields(),dtype=np.uint8)
        self.plant_atlas_sha = sha(self.inputs/'plants/plant-rgba.npy')

    def read_model(self, path, *, remove_j=False):
        key = (str(path), remove_j)
        if key in self.models:
            return self.models[key].copy()
        doc = json.loads(Path(path).read_text())
        mapping = {}
        for i, texture in enumerate(doc['textures']):
            raw = base64.b64decode(texture['source'].split(',',1)[1])
            tile = Image.open(BytesIO(raw)).convert('RGBA')
            # Embedded native texels repeat at original size within the uniform sampler.
            pixels = np.array(tile)
            h,w = pixels.shape[:2]
            if 256 % h or 256 % w:
                raise ValueError('Texture dimensions must divide 256')
            index = len(self.tiles)
            self.tiles.append(np.tile(pixels,(256//h,256//w,1)))
            mapping[i] = (index,w,h)
            mapping[texture.get('uuid',str(i))] = (index,w,h)
        triangles = []
        for element in doc['elements']:
            if remove_j and 'J' in element.get('name',''):
                continue
            if element.get('type') != 'mesh':
                raise ValueError('Mesh-only source expected')
            vertices = element['vertices']
            for face in element['faces'].values():
                material = face.get('texture')
                if material is None or material is False:
                    continue
                texture_index, tw, th = mapping[material]
                ids = face['vertices']
                xyz = np.array([vertices[v] for v in ids],float)/16
                uv = np.array([face['uv'][v] for v in ids],float)/256
                normal = norm(np.cross(xyz[1]-xyz[0],xyz[2]-xyz[0]))
                if texture_index > mapping[0][0] and normal[1] < 0:
                    normal = -normal
                v = np.zeros((len(ids),15),dtype=np.float32)
                v[:,:3],v[:,3:6],v[:,6:8],v[:,8],v[:,9:12] = xyz,normal,uv,texture_index,1.
                if 'root' in element.get('name','').lower():v[:,13]=2 if 'J-root' in element.get('name','') else 1
                for k in range(1,len(ids)-1):
                    triangles.append(v[[0,k,k+1]])
        self.models[key] = np.asarray(triangles,dtype=np.float32)
        return self.models[key].copy()

    def terrain_mesh(self, site, version, flat=False, data=None):
        data = self.land.build(site,version) if data is None else data
        xyz = np.asarray(data['vertices'])[np.asarray(data['faces'])]
        normals = norm(np.cross(xyz[:,1]-xyz[:,0],xyz[:,2]-xyz[:,0]))
        normals = np.where(normals[:,1,None] < 0, -normals,normals)
        a = np.zeros((len(xyz),3,15),np.float32)
        a[:,:,:3],a[:,:,3:6],a[:,:,9:12] = xyz,normals[:,None],1.
        tangent = norm(np.cross([0,0,1],normals))
        bad = np.linalg.norm(tangent,axis=1)<.5
        tangent[bad] = [1,0,0]
        bitangent = norm(np.cross(normals,tangent))
        a[:,:,6] = np.einsum('nvi,ni->nv',xyz,tangent)/16
        a[:,:,7] = np.einsum('nvi,ni->nv',xyz,bitangent)/16
        mapping = {'grass':1,'trail':2,'earth':3,'gravel':4,'rock':5,'silt':6,'turf':7,
                   'sand':4,'basalt':5,'ash':6,'water':216,'scree':5}
        # A static reference color for D02 water occupies its own source tile.
        if len(self.tiles)==216:
            tile=np.empty((256,256,4),dtype=np.uint8);tile[:]=[95,133,133,255];self.tiles.append(tile)
        for material in set(data['material']):
            mask=np.array(data['material'])==material
            a[mask,:,8]=mapping[material]
            if material=='basalt': a[mask,:,9:12]=[.53,.55,.55]
            if material=='ash': a[mask,:,9:12]=[.89,.87,.83]
            if material=='sand': a[mask,:,9:12]=[1.2,1.13,1.03]
        if site=='futaiwa' and version=='old':a[:,:,12]=1.
        if not flat:
            coordinates=np.round(xyz.reshape(-1,3),6)
            _,groups=np.unique(coordinates,axis=0,return_inverse=True)
            face_area=np.linalg.norm(np.cross(xyz[:,1]-xyz[:,0],xyz[:,2]-xyz[:,0]),axis=1)
            contributions=np.repeat(normals*face_area[:,None],3,axis=0)
            total=np.zeros((groups.max()+1,3),float)
            np.add.at(total,groups,contributions)
            average=norm(total)
            agreement=(np.repeat(normals,3,axis=0)*average[groups]).sum(axis=1)
            least=np.ones(len(total));np.minimum.at(least,groups,agreement)
            # Share continuous-surface normals, preserve real folds over 40 degrees.
            smooth=least[groups]>np.cos(np.deg2rad(20))
            corner_normals=np.repeat(normals,3,axis=0)
            corner_normals[smooth]=average[groups[smooth]]
            a[:,:,3:6]=corner_normals.reshape(-1,3,3)
            a[:,:,14]=1.
        return a

    def water_mesh(self,site):
        if site=='volcano':return np.empty((0,3,15),np.float32)
        z,x=np.mgrid[:128,:112].astype(float)
        if site=='futaiwa':
            wet=self.basin['water_kind']>0
            h=self.basin['water']
            heights=np.stack([h[:-1,:-1],h[:-1,1:],h[1:,:-1],h[1:,1:]],axis=-1)
        else:
            wet=np.ones(x.shape,bool);heights=np.full((*x.shape,4),60.)
        p=np.stack([np.stack([x,heights[:,:,0],z],axis=-1),
                    np.stack([x+1,heights[:,:,1],z],axis=-1),
                    np.stack([x,heights[:,:,2],z+1],axis=-1),
                    np.stack([x+1,heights[:,:,3],z+1],axis=-1)],axis=2)[wet]
        p=p[:,[[0,3,1],[0,2,3]]].reshape(-1,3,3)
        valid=np.isfinite(p).all(axis=(1,2));p=p[valid]
        a=np.zeros((len(p),3,15),np.float32)
        a[:,:,:3]=p;a[:,:,4]=1;a[:,:,8]=216;a[:,:,9:12]=1
        return a

    def old_layers(self):
        result=[]
        for layer in ('floor','herbs','shrubs','wood','leaves','grass','flowers'):
            a = np.load(self.inputs/'geometry'/f'{layer}.npy').reshape(-1,3,15)
            keep=np.ones(len(a),bool)
            for name in ('T076-121','T061-094','T043-010','R049-038'):
                for first,last in self.tree_ranges[name].get(layer,[]):
                    keep[first:last]=False
            if layer in ('wood','leaves'):
                # Apply the saved leaf-plane revision before removing registered trees.
                a,_=archived_foliage.edit(a.reshape(-1,15))
                a=a.reshape(-1,3,15)
            a=a[keep].copy();a[:,:,6:8]/=4;a[:,:,12:]=0.
            result.append(a)
        for entry in self.registered:
            name=entry['id']
            source=HERE.parent.parent/'d01/T043-010-crown.bbmodel' if name=='T043-010' else SOURCE/f'{name}.bbmodel'
            a=self.read_model(source);a[:,:,:3]+=entry['origin_m'];result.append(a)
        # The 49-page state includes four small surface veneers at the ridge.
        shells=self.ridge.rock_shells().copy();shells[:,:,:3]+=self.ridge.O;result.append(shells)
        return result

    def plant_instances(self, site):
        record = {}
        result = []
        # Reuse accepted C plant geometry and its source owner IDs without scaling.
        for kind in ('grass','flowers'):
            source = np.load(self.inputs/'geometry'/f'{kind}.npy').reshape(-1,3,15)
            owners = np.load(self.inputs/'plants'/f'{kind}-owners.npy')
            table = np.load(self.inputs/'plants/plants.npz')[kind]
            xyz=np.zeros((len(table),3));xyz[:,0]=table[:,0];xyz[:,2]=table[:,1]
            xyz[:,1]=np.array([self.ridge.terrain_height(x,z) for x,z in table[:,:2]])
            proposed=xyz.copy()
            angle={'futaiwa':0,'estuary':90,'coast':180,'volcano':-90}[site]
            theta=np.deg2rad(angle)
            rotation=np.array([[np.cos(theta),0,np.sin(theta)],[0,1,0],[-np.sin(theta),0,np.cos(theta)]])
            proposed=(xyz-[56,0,64])@rotation.T+[56,0,64]
            inside=(proposed[:,0]>0)&(proposed[:,0]<112)&(proposed[:,2]>0)&(proposed[:,2]<128)
            query=proposed.copy()
            query[:,0]=np.clip(query[:,0],0,111.999)
            query[:,2]=np.clip(query[:,2],0,127.999)
            proposed[:,1]=np.array([self.land.height(site,'new',x,z) for x,_,z in query])
            ground=np.array([str(self.land.surface(site,'new',x,z)) for x,_,z in query])
            eligible=inside&np.isin(ground,['grass','earth','turf','silt'])
            # Fluvial gravel bars and exposed rock keep their bare outline.
            active_owners=owners[eligible[owners]]
            a=source[eligible[owners]].copy()
            a[:,:,:3]=(a[:,:,:3]-xyz[active_owners,None])@rotation.T+proposed[active_owners,None]
            a[:,:,3:6]=a[:,:,3:6]@rotation.T
            a[:,:,6:8]/=4;a[:,:,12:]=0.
            result.append(a)
            reason=np.where(eligible,'placed',np.where(inside,'bare-or-water','outside-site'))
            record[kind]={'rotation_y_deg':angle,'source_id':np.arange(len(table)).tolist(),'old_xyz_m':xyz.round(6).tolist(),
                          'candidate_xyz_m':proposed.round(6).tolist(),'visible':eligible.tolist(),
                          'reason':reason.tolist(),'geometry_buffer_sha256':hashlib.sha256(source).hexdigest(),
                          'source_table_sha256':hashlib.sha256(table).hexdigest(),
                          'source_triangles':len(source),'visible_triangles':len(a)}
        save_json(HERE/f'plant-placement-{site}.json',record)
        return result

    def new_wood(self,site):
        rng=np.random.default_rng({'futaiwa':33021,'estuary':9910,'coast':127,'volcano':506}[site])
        pine=['forest-pine','forest-pine-a','forest-pine-b']
        alder=['alder','alder-bank']
        cluster_sets={
            'futaiwa':[
                ('pine-west-north',[27,26],[13,18],18,pine),
                ('pine-soil-shoulder',[32,54],[14,18],20,pine),
                ('pine-valley-west',[32,99],[18,18],22,pine),
                ('pine-south-shoulder',[48,116],[13,9],12,pine),
                ('alder-water-90',[float(self.land.river_reference(90)[0])-7,90],[9,16],15,alder),
                ('alder-water-53',[float(self.land.river_reference(53)[0])-8,53],[9,14],14,alder)],
            'estuary':[
                ('west-floodplain',[31,39],[17,22],19,alder),
                ('east-floodplain',[88,43],[15,24],20,alder),
                ('west-levee',[22,81],[13,20],12,alder),
                ('inland-wood',[32,12],[22,10],14,pine)],
            'coast':[
                ('sheltered-dune-wood',[27,29],[22,20],25,['coast127']),
                ('lee-of-headland',[82,17],[24,17],22,['coast127'])],
            'volcano':[]
        }
        clusters=cluster_sets[site]
        placements=[]
        rejected={'outside-domain':0,'bare-or-wet':0,'root-footprint':0,'route-clearance':0,'spacing':0}
        used=[]
        def admissible(x,z,spacing):
            if x<3 or x>109 or z<3 or z>125:
                rejected['outside-domain']+=1;return False
            offsets=np.array([[0,0],[1.7,0],[-1.7,0],[0,1.7],[0,-1.7],[1.2,1.2],[-1.2,-1.2],[1.2,-1.2],[-1.2,1.2]])
            points=offsets+[x,z]
            mats=self.land.surface(site,'new',points[:,0],points[:,1])
            ground=self.land.height(site,'new',points[:,0],points[:,1])
            water=self.land.water_height(site,points[:,0],points[:,1])
            if not np.all(np.isin(mats,['grass','earth','silt','turf'])) or np.any(np.isfinite(water)&(ground<water+.10)):
                rejected['bare-or-wet']+=1;return False
            if float(np.ptp(ground))>.9:
                rejected['root-footprint']+=1;return False
            if site=='futaiwa' and float(self.land.ROUTE_TREE.query([x,z])[0])<2.5:
                rejected['route-clearance']+=1;return False
            if any((xx-x)**2+(zz-z)**2<spacing**2 for xx,zz in used):
                rejected['spacing']+=1;return False
            return True
        for cluster,center,radii,count,variants in clusters:
            variants=[name for name in variants if (WORK/'flora'/f'{name}.bbmodel').exists()]
            accepted=0
            for attempt in range(count*65):
                distance=np.sqrt(rng.random());angle=rng.uniform(0,2*np.pi)
                if rng.random()>1-distance**2:continue
                x=center[0]+np.cos(angle)*radii[0]*distance
                z=center[1]+np.sin(angle)*radii[1]*distance
                if not admissible(x,z,3.7):continue
                model=variants[accepted%len(variants)]
                turn=float(rng.uniform(-180,180))
                if site=='coast':
                    cfg=self.land.INPUT['coast']
                    slope=(self.land.curve(cfg['shore_knots_x'],cfg['shore_knots_z'],x+.5)-self.land.curve(cfg['shore_knots_x'],cfg['shore_knots_z'],x-.5))
                    # The coastal specimen's local -X points inland.
                    turn=float(np.rad2deg(np.arctan2(-1.,-slope)))
                placements.append((model,x,z,turn,cluster))
                used.append((x,z));accepted+=1
                if accepted==count:break
        if site=='futaiwa':
            placements=[p for p in placements if np.hypot(p[1]-76.5,p[2]-121.5)>5 and np.hypot(p[1]-61.5,p[2]-94.5)>3]
            placements.extend([('ridge-pine',76.5,121.5,0.,'registered-J'),('alder',61.5,94.5,0.,'registered-alder')])
        out=[];records=[]
        def instance(name,x,z,turn,label,is_j=False):
            source=WORK/'flora'/f'{name}.bbmodel'
            a=self.read_model(source)
            theta=np.deg2rad(turn);rotation=np.array([[np.cos(theta),0,np.sin(theta)],[0,1,0],[-np.sin(theta),0,np.cos(theta)]])
            y=77.9375 if is_j else float(self.land.height(site,'new',x,z))
            a[:,:,:3]=a[:,:,:3]@rotation.T+[x,y,z]
            a[:,:,3:6]=a[:,:,3:6]@rotation.T
            root=a[:,0,13]==1
            max_adjust=0.
            if root.any() and not is_j:
                p=a[root,:,:3].copy()
                top=float(p[:,:,1].max());bottom=float(p[:,:,1].min())
                fraction=np.clip((top-p[:,:,1])/max(top-bottom,.125),0,1)
                delta=self.land.height(site,'new',p[:,:,0],p[:,:,2])-y
                change=delta*fraction
                p[:,:,1]+=change
                a[root,:,:3]=p
                normal=norm(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]))
                a[root,:,3:6]=normal[:,None]
                tangent=norm(p[:,1]-p[:,0]);bitangent=norm(np.cross(normal,tangent))
                a[root,:,6]=np.einsum('nvi,ni->nv',p,tangent)/16
                a[root,:,7]=np.einsum('nvi,ni->nv',p,bitangent)/16
                max_adjust=float(np.max(np.abs(change)))
            out.append(a)
            records.append({'id':f'{site}-{label}-{len(records):03d}','community':label,'model':f'flora/{name}.bbmodel',
                            'model_sha256':sha(source),'xyz_m':[x,y,z],'rotation_y_deg':turn,'scale':1.,
                            'leaf_uv_scale':1.,'registered_j':is_j,'root_lower_vertices_follow_land':bool(root.any() and not is_j),
                            'root_max_y_adjustment_m':max_adjust,'triangles':len(a)})
        for name,x,z,turn,cluster in placements:
            instance(name,x,z,turn,cluster,site=='futaiwa' and cluster=='registered-J')
        # Shrub clusters occupy sheltered earth. Their edge density tends to zero.
        shrub_cores={
            'futaiwa': [([40,55],[8,11],11),([47,95],[10,12],10),([53,113],[9,7],8),([60,82],[6,8],6)],
            'estuary':[([31,50],[10,13],12),([86,73],[11,14],11)],
            'coast':[([24,46],[14,9],11),([68,29],[15,9],11)],'volcano':[]
        }[site]
        shrub_points=[]
        for index,(center,radii,count) in enumerate(shrub_cores):
            accepted=0
            for attempt in range(count*50):
                distance=np.sqrt(rng.random());angle=rng.uniform(0,2*np.pi)
                if rng.random()>(1-distance)**1.3:continue
                x=center[0]+np.cos(angle)*radii[0]*distance
                z=center[1]+np.sin(angle)*radii[1]*distance
                if not admissible(x,z,2.8):continue
                if site=='futaiwa' and float(self.land.ROUTE_TREE.query([x,z])[0])<3.2:continue
                if any((x-xx)**2+(z-zz)**2<2.1**2 for xx,zz in shrub_points):continue
                name='shrub-edge' if distance>.55 and (WORK/'flora/shrub-edge.bbmodel').exists() else 'shrub'
                instance(name,x,z,float(rng.uniform(-180,180)),f'shrub-community-{index}')
                shrub_points.append((x,z));accepted+=1
                if accepted==count:break
        self.community_records=getattr(self,'community_records',{})
        self.community_records[site]={'tree_cores':clusters,'shrub_cores':shrub_cores,'rejected_candidates':rejected,
                                     'seed':{'futaiwa':33021,'estuary':9910,'coast':127,'volcano':506}[site],
                                     'tree_minimum_spacing_m':3.7,'root_footprint_radius_m':1.7,
                                     'root_max_height_range_m':.9,'route_tree_clearance_m':2.5,
                                     'route_shrub_clearance_m':3.2}
        save_json(HERE/'communities.json',self.community_records)
        return out,records

    def scene(self,site,version):
        key=(site,version)
        if key in self.scenes:return self.scenes[key]
        layers=[self.terrain_mesh(site,version),self.water_mesh(site)]
        records=[]
        if version=='old':
            layers+=self.old_layers()
        else:
            woody,records=self.new_wood(site)
            layers+=woody+self.plant_instances(site)
        scene=np.ascontiguousarray(np.concatenate(layers),dtype=np.float32)
        self.scenes[key]=scene
        self.scene_records[f'{site}-{version}']={'triangles':len(scene),'geometry_sha256':hashlib.sha256(scene).hexdigest(),
                 'tree_instances':records,'source_kind':'49-page archived reconstruction' if version=='old' else 'candidate terrain and rebuilt tree sources',
                 'tree_source_mix':'archived only' if version=='old' else 'new flora models only; accepted J in its registered origin',
                 'support_source_sha256':sha(BASIN_PATH),'source_code_hashes':self.source_hashes}
        return scene

    def render(self,site,version,eye,target,fov,width,height,mode='textured',terrain_only=False,flat=False,mesh_override=None):
        if mesh_override is not None:
            a=mesh_override
        else:
            a=self.terrain_mesh(site,version,flat=flat) if terrain_only else self.scene(site,version)
        atlas=np.ascontiguousarray(self.tiles,dtype=np.uint8)
        forward=norm(np.array(target)-eye);right=norm(np.cross([0,1,0],forward));up=np.cross(forward,right)
        camera=np.r_[eye,right,up,forward,width/(2*np.tan(np.deg2rad(fov/2))),0].astype(np.float64)
        rgb=np.empty((height,width,3),np.uint8)
        yy=np.linspace(0,1,height)[:,None,None]
        rgb[:]=(np.array([155,185,201])*(1-yy)+np.array([214,222,213])*yy)
        if mode=='clay':rgb[:]=[227,232,230]
        depth=np.zeros((height,width),np.float32)
        ids=np.full((height,width),-1,dtype=np.int16)
        self.lib(a.ctypes.data,a.size//15,atlas.ctypes.data,width,height,camera.ctypes.data,depth.ctypes.data,ids.ctypes.data,rgb.ctypes.data,int(mode=='clay'),self.old_mfield.ctypes.data)
        return Image.fromarray(rgb),{'eye_m':list(map(float,eye)),'target_m':list(map(float,target)),'hfov_deg':fov,'width':width,'height':height,'mode':mode,'terrain_only':terrain_only,'triangles':len(a),'flat_normals':flat,'source_code_hashes':self.source_hashes,'positions_sha256':hashlib.sha256(np.ascontiguousarray(a[:,:,:3])).hexdigest()}

def camera_set(studio):
    old=studio.ridge
    return {
        'normal':{'eye':[37.79566,74.29566,74.9393],'target':[78,77,57],'fov':82,'label':'採用道の通常目線'},
        'floor':{'eye':[58.03,67.75,86.08],'target':[60.8,65.8,88.5],'fov':72,'label':'道端の草花と裸地'},
        'overview':{'eye':[94,119,121],'target':[55,75,74],'fov':52,'label':'尾根 → 斜面 → 谷底 → 川岸'},
        'ridge-reference':{'eye':[70.5,float(old.support(70.5,112)+1.62),112],'target':[76.3,82.3,121.5],'fov':80,'label':'通常目線'},
        'far':{'eye':[56,float(old.support(56,120.5)+1.62),120.5],'target':[76.5,82.6,121.5],'fov':80,'label':'引き'},
        'foot':{'eye':[70.5,float(old.support(70.5,112)+1.62),112],'target':[76,74.8,117],'fov':66,'label':'足元と群落の境'},
        'bank':{'eye':[71,64.97,86.8],'target':[62.5,65.7,90.4],'fov':78,'label':'谷底から川岸'},
    }

def pair_image(left,right,label,clay=False):
    w,h=left.size
    board=Image.new('RGB',(2*w,h+100),'#f3f3eb');draw=ImageDraw.Draw(board)
    font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',21,index=0)
    bold=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24,index=0)
    draw.text((20,9),'旧  49頁版の原本',font=bold,fill='#47534c')
    draw.text((w+20,9),'新  全景から再設計した候補',font=bold,fill='#245d45')
    board.paste(left,(0,52));board.paste(right,(w,52))
    draw.text((20,h+63),label+'　／　同一カメラ・光・縮尺　／　'+('形の比較' if clay else '材と陰影'),font=font,fill='#354d42')
    return board

def make_movie(studio,cameras):
    fps=15;width=720;height=405;duration=4
    header,footer=44,51
    video_path=HERE/'landscape-lateral.mp4'
    ffmpeg=['ffmpeg','-y','-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24',
            '-s',f'{width*2}x{header+height+footer}','-framerate',str(fps),'-i','-','-an',
            '-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(video_path)]
    regular=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',18,index=0)
    bold=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22,index=0)
    canvas=Image.new('RGB',(width*2,header+height+footer),'#f3f3eb')
    pen=ImageDraw.Draw(canvas)
    pen.text((16,7),'旧  49頁版',font=bold,fill='#47534c')
    pen.text((width+16,7),'新  全景再設計の候補',font=bold,fill='#245d45')
    frames=[]
    pixel_digest=hashlib.sha256()
    cuts=[('overview',2.8),('normal',.65),('floor',.65),('bank',.65)]
    with subprocess.Popen(ffmpeg,stdin=subprocess.PIPE) as process:
        for cut,(view,distance) in enumerate(cuts):
            spec=cameras[view]
            eye=np.array(spec['eye'],float)
            aim=np.array(spec['target'],float)
            forward=norm(aim-eye);right=norm(np.cross([0,1,0],forward));right[1]=0
            for frame in range(fps*duration):
                progress=frame/(fps*duration-1)
                offset=-distance*np.cos(np.pi*progress)
                pose=eye+right*offset
                if view!='overview':pose[1]=float(studio.ridge.support(pose[0],pose[2])+1.62)
                # Identical survey camera path for old and candidate view.
                for panel,version in enumerate(['old','new']):
                    im,meta=studio.render('futaiwa',version,pose,aim,spec['fov'],width,height)
                    canvas.paste(im,(width*panel,header))
                pen.rectangle((0,header+height,width*2,canvas.height),fill='#f3f3eb')
                pen.text((16,header+height+8),spec['label']+f'  横位置 {offset:+.2f} m',font=regular,fill='#354d42')
                pen.text((width+16,header+height+8),'同一カメラ・光・縮尺  ／  設計撮影',font=regular,fill='#354d42')
                frame_bytes=canvas.tobytes()
                pixel_digest.update(frame_bytes)
                process.stdin.write(frame_bytes)
                index=len(frames)
                frames.append({'frame':index,'time_s':index/fps,'cut':view,'eye_m':pose.tolist(),
                               'target_m':aim.tolist(),'hfov_deg':spec['fov'],'lateral_m':offset})
                if frame in (0,fps*duration//2,fps*duration-1):
                    canvas.save(HERE/f'motion-{view}-{frame:02d}.jpg',quality=93,subsampling=0)
            print('movie',view,flush=True)
        process.stdin.close()
        if process.wait():raise RuntimeError('Video encoding failed')
    save_json(HERE/'motion-cameras.json',{'fps':fps,'frames':len(frames),'duration_s':len(frames)/fps,
             'size_px':[width*2,header+height+footer],'frames_camera':frames,
             'rendered_pixel_sha256':pixel_digest.hexdigest(),'static_water_reference':True,
             'plant_placement':'plant-placement-futaiwa.json','source_commit':'a3666fbce4d9f1d0612d43ef12b9989d7c8271ca'})


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--mode',choices=['preview','stills','movie','all'],default='all')
    args=parser.parse_args()
    studio=Studio(args.inputs)
    cameras=camera_set(studio)
    save_json(HERE/'cameras.json',cameras)
    shots={}
    wanted=['overview','normal','floor','ridge-reference','far','foot','bank']
    if args.mode=='preview':wanted=['overview','normal','bank']
    if args.mode in ('stills','all','preview'):
        spec=cameras['overview'];flat_pair=[]
        for version in ('old','new'):
            im,meta=studio.render('futaiwa',version,spec['eye'],spec['target'],spec['fov'],960,540,'clay',terrain_only=True,flat=True)
            name=f'futaiwa-overview-flat-{version}.jpg';im.save(HERE/name,quality=94,subsampling=0)
            flat_pair.append(im);shots[name]={'site':'futaiwa','version':version,**meta}
        pair_image(*flat_pair,'同じ形状の面法線検査',True).save(HERE/'futaiwa-overview-flat.jpg',quality=94,subsampling=0)
        for view in wanted:
            spec=cameras[view]
            for mode in ('clay','textured'):
                pair=[]
                for version in ('old','new'):
                    image,meta=studio.render('futaiwa',version,spec['eye'],spec['target'],spec['fov'],960,540,mode,terrain_only=(view=='overview' and mode=='clay'))
                    filename=f'futaiwa-{view}-{mode}-{version}.jpg'
                    image.save(HERE/filename,quality=94,subsampling=0)
                    pair.append(image);shots[filename]={'site':'futaiwa','version':version,**meta}
                pair_image(*pair,spec['label'],mode=='clay').save(HERE/f'futaiwa-{view}-{mode}.jpg',quality=94,subsampling=0)
                print(view,mode,flush=True)
        if args.mode!='preview':
            representatives={
              'estuary':{'eye':[102,91,133],'target':[55,61,74],'fov':62,'label':'下流・河口  凹岸と砂礫洲'},
              'coast':{'eye':[107,88,122],'target':[53,63,58],'fov':67,'label':'砂浜・岩礁  入り江と岩岬'},
              'volcano':{'eye':[96,95,110],'target':[52,67,66],'fov':62,'label':'火山固定地形  火口と灰のくぼみ'}
            }
            for site,spec in representatives.items():
                cameras[site+'-overview']=spec
                for mode in ('clay','textured'):
                    im,meta=studio.render(site,'new',spec['eye'],spec['target'],spec['fov'],1440,810,mode,terrain_only=(mode=='clay'))
                    name=f'{site}-overview-{mode}.jpg';im.save(HERE/name,quality=94,subsampling=0)
                    shots[name]={'site':site,'version':'new',**meta}
                    print(site,mode,flush=True)
    if args.mode in ('all','movie'):
        make_movie(studio,cameras)
    save_json(HERE/'cameras.json',cameras)
    save_json(HERE/'scene-manifest.json',studio.scene_records)
    if shots:save_json(HERE/'shot-manifest.json',shots)

if __name__=='__main__':
    main()
