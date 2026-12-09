"""Matched offline design renders from the saved editable mesh bytes."""
from pathlib import Path
import argparse,base64,importlib.util,json,os,sys,hashlib
import numpy as np
from PIL import Image,ImageDraw,ImageFont

HERE=Path(__file__).resolve().parent;OUT=HERE.parent;REPO=OUT.parents[2]
WORK=Path(os.environ.get('P01_WORK',str(REPO/'build/design01-work')))
OLD=REPO/'docs/experience-design/owner-reviews/supplement/d01-blockbench'
spec=importlib.util.spec_from_file_location('p01_raster',OLD/'render-review.py');rr=importlib.util.module_from_spec(spec);spec.loader.exec_module(rr)
rr.SCRATCH=WORK;rr.OUT=OUT/'figures'
def save(p,d):rr.save(p,d)
def hydrate():
    cache=REPO/'build/design01';cache.mkdir(parents=True,exist_ok=True)
    paths={}
    for n,p in [('a',OLD/'terrain/futaiwa-a.compact.bbmodel'),('b',OLD/'terrain/futaiwa-b.compact.bbmodel'),('shelves',REPO/'docs/experience-design/rebaseline/books/D01/shelves.bbmodel')]:
        d=json.loads(p.read_text())
        for t in d['textures']:
            if t.get('source','').startswith('data:'):continue
            name=Path(t['name']).name;f=WORK/'minecraft-materials/tiles-256'/name
            if not f.exists():f=OUT/'materials/repeat256'/name
            t['source']='data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode();t['internal']=True
        paths[n]=cache/f'{n}.bbmodel';paths[n].write_text(json.dumps(d,separators=(',',':')))
    return paths

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--quick',action='store_true');parser.add_argument('--views');args=parser.parse_args()
    cfg=json.loads((OUT/'scene.json').read_text());r=rr.Review();paths=hydrate()
    old_doc=json.loads(paths['b'].read_text());omitted=tuple(e['name'] for e in old_doc['elements'] if e.get('d01',{}).get('closed_body'))
    original=r.model(paths['b'],exclude=omitted);old_current=np.concatenate([original,r.model(paths['shelves'])])
    new=r.model(OUT/'models/futaiwa-r1.bbmodel')
    # Identical accepted grass/flowers and J-root specimen accompany both terrains.
    plants=r.inherited_plants()
    jp=REPO/'docs/experience-design/review-sources/tree-revision/T076-121.bbmodel'
    jrecord=REPO/'docs/progress/09.1-02/futaiwa/foot/inputs/T076-121.json'
    jorigin=json.loads(jrecord.read_text())['objects']['T076-121']['origin']
    tree=r.model(jp,offset=jorigin)
    jdoc=json.loads(jp.read_text())
    jroot=r.model(jp,offset=jorigin,exclude=tuple(e['name'] for e in jdoc['elements'] if e['name']!='roots-trunk-060'))
    water=r.water('futaiwa')
    oldscene=np.concatenate([old_current,plants,tree,water]);newscene=np.concatenate([new,plants,tree,water])
    reports=[]
    keys=args.views.split(',') if args.views else (['overview','eye'] if args.quick else ['overview','eye','foot','rock','bank','J','ledge-detail'])
    for view in keys:
        cam=cfg['cameras'][view]
        for name,ar in [('current',oldscene),('new',newscene)]:
          for mode in ['clay','textured']:
            # Clay deliberately removes vegetation/water to expose full land silhouette.
            model=old_current if name=='current' else new
            data=model if mode=='clay' else ar
            if view=='J':
                data=np.concatenate([model,jroot]) if mode=='clay' else np.concatenate([model,plants,jroot])
            im,meta=r.shot(data,'futaiwa-'+view+'-'+name+'-'+mode,cam['eye'],cam['target'],fov=cam['fov'],width=1600,height=900,mode=mode)
            reports.append(meta)
    if not args.quick and not args.views:
      for site in ['estuary','coast','volcano']:
        cam=cfg['cameras'][site]
        oldp=REPO/'docs/experience-design/owner-reviews/supplement/d01-landscape/terrain'/f'{site}-new.bbmodel'
        for label,path in [('history47',oldp),('new',OUT/'models'/f'{site}-r1.bbmodel')]:
          ar=r.model(path)
          if site!='volcano':ar=np.concatenate([ar,r.water(site)])
          for mode in ['clay','textured']:
            im,meta=r.shot(ar,site+'-'+label+'-'+mode,cam['eye'],cam['target'],fov=cam['fov'],width=1600,height=900,mode=mode);reports.append(meta)
      # The headland front is judged from the same sea-side position in both versions.
      for label,path in [('history47',REPO/'docs/experience-design/owner-reviews/supplement/d01-landscape/terrain/coast-new.bbmodel'),('new',OUT/'models/coast-r1.bbmodel')]:
        ar=np.concatenate([r.model(path),r.water('coast')]);cam=cfg['cameras']['coast-front']
        for mode in ['clay','textured']:
          im,meta=r.shot(ar,'coast-front-'+label+'-'+mode,cam['eye'],cam['target'],fov=cam['fov'],width=1600,height=900,mode=mode);reports.append(meta)
      # Three design reference views from ONE position. These contain no FPS measurements.
      for view in ['fps-front-a','fps-foot','fps-front-b']:
        cam=cfg['cameras'][view]
        im,meta=r.shot(newscene,view,cam['eye'],cam['target'],fov=cam['fov'],width=1200,height=900,mode='textured');reports.append(meta)
      cam=cfg['cameras']['boundary'];ar=r.model(OUT/'models/boundary-r1.bbmodel')
      for mode in ['clay','textured']:
        im,meta=r.shot(ar,'boundary-'+mode,cam['eye'],cam['target'],fov=cam['fov'],width=1600,height=900,mode=mode);reports.append(meta)
    if args.views and (OUT/'render-manifest.json').exists():
        merged={x['image']:x for x in json.loads((OUT/'render-manifest.json').read_text())['images']}
        merged.update({x['image']:x for x in reports});reports=list(merged.values())
    save(OUT/'render-manifest.json',{'version':cfg['version'],'images':reports,'baseline':'saved B substrate only (closed bodies excluded per rebaseline scene.py) plus local shelves; same C/J backdrop on both sides','C_plants':{'grass':5737,'flowers':519,'exact_saved_geometry':True},'J_tree_source':str(jp.relative_to(REPO)),'J_world_origin_m':jorigin,'J_placement_source':str(jrecord.relative_to(REPO)),'forest_08_scope':'Only the fixed comparison tree and accepted C are included. Only J root adoption is inherited; whole tree/forest composition is not re-adopted.','Minecraft':False})

if __name__=='__main__':main()
