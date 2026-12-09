"""Offline terrain comparison. Run with --assets holding materials/ and adopted-meadow/.
Material hydration and meadow reconstruction commands are in README.md.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import sys

import numpy as np
from PIL import Image

BOOK = Path(__file__).resolve().parent
DESIGN = BOOK.parents[2]
REPO = DESIGN.parents[1]
BASE = DESIGN / 'owner-reviews/supplement/d01-blockbench'
TEMP = REPO / 'build' / 'd01-notched-shelf'
TEMP.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(BASE / 'terrain'))
import build_terrain as terrain


def read(path):
    return json.loads(path.read_text())


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def loop(body, low, high, material, inward=False):
    for i in range(len(low)):
        j = (i + 1) % len(low)
        quad = [low[i], high[i], high[j], low[j]]
        if inward:
            quad.reverse()
        body.face(quad[:3], material)
        body.face([quad[0], quad[2], quad[3]], material)


def cap(body, ring, material, upper=True):
    for a, b, c in terrain.earclip(ring[:, [0, 2]]):
        body.face(ring[[c, b, a] if upper else [a, b, c]], material)


def make_pair(index, spec):
    shape = ([(76.4,59.8),(80.0,56.3),(83.4,55.1),(86.3,55.5),(90.7,54.9),(93.1,55.8),(91.9,58.6),(87.4,61.0),(83.6,61.6),(79.2,64.1),(76.6,63.2)] if index==0 else [(77.7,49.9),(81.5,48.9),(83.9,47.2),(88.1,47.3),(91.8,46.9),(93.4,48.3),(92.5,50.2),(90.7,51.9),(86.4,52.3),(83.6,53.6),(80.8,54.1),(78.5,53.8)])
    poly = np.array(shape, float)
    center = poly.mean(0)
    # The hollow follows the perimeter with a different centre and shorter span.
    pocket = np.array([84.4, 59.25] if index == 0 else [89.4, 50.3])
    inner = pocket + (poly - center) * ([.42, .28] if index == 0 else [.34, .35])
    bottom = 75.662 if index else 74.
    roof_center = 83.65 if index == 0 else 85.7
    slope = np.array([.67, -.20]) if index == 0 else np.array([.69, -.19])
    def lift(points, offset):
        return np.c_[points[:, 0], roof_center + (points - center) @ slope + offset, points[:, 1]]
    # Fold the outer rim and lower the west shoulder. The inner bed stays planar.
    lip = lift(poly, ([-.72,-.28,.25,.58,.94,.55,.19,.22,-.49,-.73,-1.03] if index==0 else [-.87,-.35,.54,.34,.92,.43,.06,.11,-.22,-.62,-.78,-.28]))
    outer_base = np.c_[poly[:, 0], np.full(len(poly),bottom), poly[:, 1]]
    midxz = poly.copy()
    midxz[:, 0] += np.clip((center[0] - poly[:,0])/7., 0, 1) * (1.1 if index else .67)
    middle = lift(midxz, -1.72)
    top = lift(inner, 0)
    floorxz = pocket + .86 * (inner - pocket)
    floor = lift(floorxz, -.72)
    dirt_top = lift(pocket + .93*(inner-pocket), -.36)
    rock = terrain.Body(f'notch-{index+1}-bedrock', 'proposed-rock-with-recess')
    soil = terrain.Body(f'notch-{index+1}-soil', 'proposed-pocket-fill')
    material = spec['material']
    loop(rock, outer_base, middle, material)
    loop(rock, middle, lip, material)
    loop(rock, top, lip, material, inward=True)
    loop(rock, floor, top, material, inward=True)
    cap(rock, outer_base, material, False)
    cap(rock, floor, material)
    cap(soil, floor, 'dirt', False)
    loop(soil, floor, dirt_top, 'dirt')
    cap(soil, dirt_top, 'grass_soil_pocket' if index==0 else 'coarse_dirt')
    return rock, soil


def model():
    base = read(BASE/'terrain/futaiwa-b.compact.bbmodel')
    control = read(BASE/'terrain/parameters.json')
    bodies = [b for n,s in enumerate(control['futaiwa']['b'][:2]) for b in make_pair(n,s)]
    checks = [dict(name=b.name, **terrain.protected_aabb(b)) for b in bodies]
    assert all(not any(row[k] for k in ['plant_anchors','route_samples','J_envelope','wet_cells']) for row in checks)
    elems = [b.export('notch-r1') for b in bodies]
    for e in elems:
        edges={}
        for face in e['faces'].values():
            v=face['vertices']
            for a,b in zip(v,v[1:]+v[:1]):
                key=tuple(sorted([a,b]));edges.setdefault(key,[]).append((a,b))
        assert all(len(s)==2 and s[0]==s[1][::-1] for s in edges.values()), e['name']
    base['name']='Notched shelves — visual layer in world metres'
    base['elements']=elems
    base['outliner']=[e['uuid'] for e in elems]
    base['unhandled_root_fields'].update(source='scene.py / notched shelf',status='review proposal; support and original C/J read-only')
    for t in base['textures']:
        t['path']=t['relative_path']=os.path.relpath(BASE/'materials/tiles-256'/t['name'], BOOK)
    save(BOOK/'shelves.bbmodel',base)
    return checks


def source_copy(source, target, textures):
    data=read(source)
    for t in data['textures']:
        if str(t.get('source','')).startswith('data:'):
            continue
        name=Path(t['relative_path']).name
        path=textures/('tiles-256' if 'tiles-256' in t['relative_path'] else '')/name
        t['path']=t['relative_path']=os.path.relpath(path,target.parent)
    target.write_text(json.dumps(data,separators=(',',':')))
    return target


def profile(doc,x,z):
    surfaces=[]
    origin=np.array(doc['unhandled_root_fields']['world_origin_m'])
    for e in doc['elements']:
        if not ('main-02' in e['name'] or 'pocket-02' in e['name'] or 'notch-2-' in e['name']):continue
        heights=set()
        for f in e['faces'].values():
            triangle=np.array([e['vertices'][q] for q in f['vertices']],float)/16+origin
            a,b,c=triangle[:3]; mat=(np.array([b-a,c-a])[:,[0,2]]).T
            if abs(np.linalg.det(mat))<1e-8:continue
            u,v=np.linalg.solve(mat,np.array([x,z])-a[[0,2]])
            if u>=-1e-8 and v>=-1e-8 and u+v<=1+1e-8:
                heights.add(round(float(a[1]+u*(b-a)[1]+v*(c-a)[1]),5))
        if heights:surfaces.append((e['name'],min(heights),max(heights)))
    return surfaces


def render(assets):
    os.environ['D01_REVIEW_WORK']=str(assets)
    mod=importlib.util.spec_from_file_location('offline_raster',BASE/'render-review.py')
    renderer=importlib.util.module_from_spec(mod);mod.loader.exec_module(renderer)
    local=TEMP/'materials'
    if not local.exists():shutil.copytree(assets/'materials',local)
    review=renderer.Review()
    common=[review.inherited_plants(),review.water('futaiwa')]
    # Same trees, locations, sky and water in every shot. All roots are read from
    # the world datum. The approved J root is included at its original position.
    positions=[('ridge-pine-mass',None,None,0),('young-pine-a-mass',52,58,75),
               ('young-pine-b-mass',48.5,56.5,161),('young-pine-c-mass',53.5,55.5,302),
               ('alder-bank-a-mass',48,82,242),('shrub-mass',52,77.5,157),
               ('shrub-planes',52.5,73,259),('young-pine-b-mass',69.5,60.5,23),
               ('shrub-mass',73.5,62.5,90),('alder-bank-c-mass',43.5,48.5,204),
               ('young-pine-a-mass',46.5,52.5,130),('young-pine-c-mass',96.5,55.5,30)]
    for name,x,z,yaw in positions:
        source=source_copy(BASE/'flora'/(name+'.bbmodel'),TEMP/(name+'.bbmodel'),local)
        off=[0,0,0] if x is None else [x,terrain.accepted_height(x,z),z]
        common.append(review.model(source,offset=off,yaw=yaw))
    common=np.concatenate(common)
    cameras=read(BASE/'terrain/parameters.json')['cameras']
    layouts={}
    for label in ['a','b','new']:
        ref='b' if label=='new' else label
        path=source_copy(BASE/'terrain'/f'futaiwa-{ref}.compact.bbmodel',TEMP/(ref+'.bbmodel'),local)
        omitted = tuple(e['name'] for e in read(path)['elements'] if e.get('d01', {}).get('closed_body')) if label=='new' else ()
        land=review.model(path,exclude=omitted)
        if label=='new':
            layer=source_copy(BOOK/'shelves.bbmodel',TEMP/'layer.bbmodel',local)
            land=np.concatenate([land,review.model(layer)])
        scene=np.concatenate([land,common])
        for camera,mode,category in [('futaiwa-matched','textured','eye'),('futaiwa-outcrop','clay','clay'),('futaiwa-overview','textured','high')]:
            c=cameras[camera]
            im,meta=review.image(scene,np.array(c['eye']),np.array(c['target']),c['fov'],width=1056,height=462,mode=mode)
            im.save(BOOK/f'{label}-{category}.jpg',quality=89,subsampling=0)
            layouts[category]=dict(camera=camera,eye_m=c['eye'],target_m=c['target'],fov_deg=c['fov'],width=1056,height=462,mode=mode)
        del scene
    return layouts,positions


def section():
    import matplotlib
    matplotlib.use('Agg')
    from matplotlib import pyplot as plt
    models=[read(BASE/'terrain'/f'futaiwa-{n}.compact.bbmodel') for n in ['a','b']]+[read(BOOK/'shelves.bbmodel')]
    fig,axes=plt.subplots(3,1,figsize=(7.2,4.4),sharex=True,sharey=True,layout='constrained')
    for ax,m,title in zip(axes,models,['A','B','N']):
        xs=np.arange(77.,94.,.0625)
        for rock in [True,False]:
            vals=[]
            for x in xs:
                row=next((r for r in profile(m,x,50.5) if (('main' in r[0] or 'bedrock' in r[0])==rock)),None)
                vals.append(row[1:] if row else (np.nan,np.nan))
            vals=np.array(vals)
            ax.fill_between(xs,vals[:,0],vals[:,1],facecolor=('#738488' if rock else '#c79151'),alpha=(.9 if rock else .72),edgecolor=('#3d5153' if rock else '#804b20'),linewidth=.8)
        ax.axvline(90,color='#7e3f86',lw=.9,ls='--');ax.set_ylim(80,96);ax.set_xlim(77,94);ax.grid(alpha=.16);ax.set_ylabel(title+'  Y (m)')
    axes[-1].set_xlabel('World X (m)  |  Z = 50.50 m')
    fig.savefig(BOOK/'section.svg',metadata={'Date':None})
    return {n:profile(m,90,50.5) for n,m in zip(['A','B','new'],models)}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--assets',type=Path,required=True)
    args=parser.parse_args()
    checks=model()
    cuts=section()
    cameras,locations=render(args.assets.resolve())
    save(BOOK/'scene.json',{'scale':'1 m = 16 BB units','visual_layer':'shelves.bbmodel','checks':checks,'camera':cameras,'trees':[list(t) for t in locations],'section_x90_z50_5_m':cuts,'base_sha256':{n:hashlib.sha256((BASE/'terrain'/f'futaiwa-{n}.compact.bbmodel').read_bytes()).hexdigest() for n in ['a','b']},'in_game':False,'blockbench_ui':False,'adoption':'pending'})
