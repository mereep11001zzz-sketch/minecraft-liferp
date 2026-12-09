"""Build the optional T043-010 crown in Blockbench and compare it to its parent.

For authoring pass --app-dir (Blockbench 5.2.4 web directory) and --chromium
(path to a Chromium executable). With no switches, render the saved models.
"""
import argparse
import hashlib
import json
import math
import mimetypes
from pathlib import Path
import tempfile
from urllib.parse import urlsplit

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import label

from lateral import DARK, MUTED, OUT, PALE, caption, unit
from tree_angles import TREES, camera_fit, load_saved_renderer

TREE = 'T043-010'
BASE = TREES / (TREE+'.bbmodel')
CANDIDATE = OUT / (TREE+'-crown.bbmodel')


def selection(model):
    parts = {e['name']:e for e in model['elements']}
    changes = {}
    for name, part in parts.items():
        if not name.startswith('leaf-planes-'):
            continue
        cluster = np.array(list(part['vertices'].values())).mean(axis=0)/16
        x, y, z = cluster
        bearing = math.degrees(math.atan2(z,x))
        if y < 5.4 and -80 < bearing < 30:
            radial_limit = .85
        elif 4 < y < 6.65 and 15 < bearing < 87:
            radial_limit = .75
        else:
            continue
        shoots = parts[name.replace('leaf-planes','new-shoots')]
        axes = []
        for i in range(0,len(shoots['faces']),6):
            caps = [shoots['faces'][format(k,'x')] for k in (i+4,i+5)]
            axes.append([np.mean([shoots['vertices'][v] for v in f['vertices']],axis=0)/16 for f in caps])
        leaf_sets = [[] for _ in axes]
        for key, face in part['faces'].items():
            ids = sorted(face['vertices'],key=lambda v:face['uv'][v][1])
            base, tip = (np.mean([part['vertices'][v] for v in pair],axis=0)/16 for pair in (ids[:2],ids[2:]))
            advance = np.linalg.norm(tip[[0,2]]) - np.linalg.norm(base[[0,2]])
            distances = []
            for root, end in axes:
                direction = end-root
                t = np.clip((base-root)@direction / (direction@direction),0,1)
                distances.append(np.linalg.norm(base-root-t*direction))
            owner = int(np.argmin(distances)); assert distances[owner] < 1e-6
            leaf_sets[owner].append((key,advance))
        selected = []
        for leaves in leaf_sets:
            # Keep a live terminal fan on every new shoot. For a near-bare shoot
            # retain the spray with the strongest outward extension.
            outermost = max(leaves,key=lambda pair:pair[1])[0]
            selected.extend(k for k,advance in leaves if advance<radial_limit and k!=outermost)
        if selected:
            changes[name] = selected
    return changes


def author(app_dir, chromium):
    from playwright.sync_api import sync_playwright
    model = json.loads(BASE.read_text()); changes = selection(model)
    def asset(route):
        parsed = urlsplit(route.request.url)
        if parsed.scheme in ('data','blob'):
            return route.continue_()
        if parsed.hostname != 'blockbench.local':
            return route.abort()
        value = app_dir / (parsed.path.lstrip('/') or 'index.html')
        if not value.is_file():
            return route.abort()
        return route.fulfill(body=value.read_bytes(),content_type=mimetypes.guess_type(str(value))[0] or 'application/octet-stream')
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=str(chromium),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        def loaded(document):
            page = browser.new_page();page.route('**/*',asset)
            page.goto('http://blockbench.local/',wait_until='domcontentloaded')
            page.wait_for_function('window.Codecs?.project && window.Blockbench?.setup_successful',timeout=90000)
            page.evaluate('m=>Codecs.project.load(m,{path:"T043-010.bbmodel"})',document)
            page.wait_for_function('Texture.all.length===2 && Texture.all.every(t=>t.img.complete && t.img.naturalWidth>0 && !t.error)',timeout=30000)
            return page
        page = loaded(model)
        exported = page.evaluate('''changes=>{
          const meshes = Mesh.all.filter(mesh=>changes[mesh.name]);
          Undo.initEdit({elements:meshes});
          for(const mesh of meshes){
            for(const key of changes[mesh.name]) delete mesh.faces[key];
            const inUse = new Set(Object.values(mesh.faces).flatMap(face=>face.vertices));
            for(const key of Object.keys(mesh.vertices)) if(!inUse.has(key)) delete mesh.vertices[key];
          }
          Undo.finishEdit('若マツの二段の側枝で内向きの葉群を間引く');
          Project.name='T043-010 / young pine crown B'; Canvas.updateAll();
          return JSON.stringify(Codecs.project.compile({raw:true,bitmaps:true,absolute_paths:false}));
        }''',changes)
        output = json.loads(exported)
        with loaded(output) as check:
            version, invalid = check.evaluate('''()=>[Blockbench.version,Mesh.all.flatMap(e=>Object.values(e.faces)).filter(f=>!f.getTexture()).length]''')
            assert version=='5.2.4' and invalid==0
        browser.close()
    compare_meshes(model,output,changes)
    CANDIDATE.write_text(exported+'\n')
    return version


def compare_meshes(before,after,changes):
    import base64, io
    old = {e['uuid']:e for e in before['elements']}
    assert len(old)==len(after['elements'])
    for part in after['elements']:
        source = old[part['uuid']]
        assert part['rotation']==source['rotation'] and part['origin']==source['origin']
        removed = set(changes.get(part['name'],[]))
        assert part['faces']=={k:f for k,f in source['faces'].items() if k not in removed}
        assert part['vertices']=={k:source['vertices'][k] for k in part['vertices']}
        assert all(v in part['vertices'] for f in part['faces'].values() for v in f['vertices'])
        if not removed: assert part['vertices']==source['vertices']
    for a,b in zip(before['textures'],after['textures']):
        def pixels(t):
            return np.array(Image.open(io.BytesIO(base64.b64decode(t['source'].split(',')[1]))).convert('RGBA'))
        assert np.array_equal(pixels(a),pixels(b))


def plate(version=None):
    originals = [json.loads(p.read_text()) for p in (BASE,CANDIDATE)]
    changes = selection(originals[0]); compare_meshes(*originals,changes)
    w,h = 608,410
    canvas = Image.new('RGB',(2*w+30,2*h+235),DARK)
    caption(canvas,(12,11),'若いマツの下枝から空を見る',35,PALE,True)
    caption(canvas,(12,62),'T043-010　左は保存済み原本、右は中段と下段の側枝を局所的に間引いた再提案。',22,MUTED)
    masks = []; evidence = {}
    with tempfile.TemporaryDirectory() as path:
        tmp = Path(path); module=load_saved_renderer(tmp); module.OUT=tmp
        guids = ['saved','proposal']
        for key,p in zip(guids,(BASE,CANDIDATE)):
            (tmp/(key+'.bbmodel')).write_bytes(p.read_bytes());module.MET[key]=module.MET[TREE]
        for row,(angle,tag) in enumerate([(65,'下から65°'),(0,'真横 0°')]):
            direction = unit(np.array([0,np.sin(np.deg2rad(angle)),np.cos(np.deg2rad(angle))])); renders=[]; ids=[]
            geometry = module.readmodel('saved')[0][:,:,:3].reshape(-1,3)
            center,fit = camera_fit(geometry,direction)
            px_m = fit * (1.45 if row==0 else 1.14);cam=module.makecam(center-1024*direction,center,50,w,h);cam[13]=px_m
            for key in guids:
                triangles,atlas,*_ = module.readmodel(key)
                pixels=np.zeros((h,w,3),np.uint8);pixels[:]=(219,230,228)
                depth=np.zeros((h,w),np.float32);mat=np.full((h,w),-1,np.int16)
                buf=np.ascontiguousarray(triangles,np.float32)
                module.lib(buf.ctypes.data,buf.size//15,atlas.ctypes.data,w,h,cam.ctypes.data,depth.ctypes.data,mat.ctypes.data,pixels.ctypes.data)
                renders.append(Image.fromarray(pixels));ids.append(mat)
            opened=(ids[0]==1)&(ids[1]==-1)
            labels,count=label(opened,structure=np.ones((3,3),int)); sizes=np.bincount(labels.ravel());sizes[0]=0
            hit=int(sizes.argmax());yy,xx=np.where(labels==hit)
            evidence[str(angle)] = {'pixels_per_m':round(px_m,4),'leaf_to_background_pixels':int(opened.sum()),'largest_connected_opening_pixels':int(sizes[hit]),'leaf_pixels_before_after':[int((m==1).sum()) for m in ids]}
            for col,im in enumerate(renders):
                x=10+col*(w+10);y=125+row*(h+43);canvas.paste(im,(x,y));draw=ImageDraw.Draw(canvas)
                label0=tag+'　／　'+('保存済み','再提案')[col];caption(canvas,(x,y-29),label0,20,PALE,True)
                if row==0:
                    # Ring the same physical projection in both views. The changed outer silhouette may be larger than the inner opening.
                    roi=(np.indices(opened.shape)[1]>w*.51)&(np.indices(opened.shape)[1]<w*.64)&(np.indices(opened.shape)[0]>h*.45)&(np.indices(opened.shape)[0]<h*.75)
                    iy,ix=np.where(opened & roi); assert len(iy)>0
                    cx=int(np.median(ix));cy=int(np.median(iy));draw.ellipse((x+cx-28,y+cy-28,x+cx+28,y+cy+28),outline='#f5c585',width=3)
    removed=sum(map(len,changes.values()));caption(canvas,(12,2*h+178),f'○ 幹右で枝の奥に背景が現れる。対象 {len(changes)} 枝群の葉面を {removed} 枚減らし、各新梢には先端側を含む葉面を残した。',21,PALE)
    caption(canvas,(12,2*h+209),'カメラ・光・UV・材は各対で共通。採用待ち。',17,MUTED)
    canvas.save(OUT/'young-crown-comparison.jpg',quality=94,subsampling=0)
    result={'model_id':TREE,'parent_sha256':hashlib.sha256(BASE.read_bytes()).hexdigest(),'candidate_sha256':hashlib.sha256(CANDIDATE.read_bytes()).hexdigest(),
            'authoring_editor':'Blockbench 5.2.4 Web / Free Model','native_edit':'局所的な葉の間引き（候補）','deleted_leaf_faces':removed,'changed_clusters':len(changes),'removed_per_mesh':changes,'views':evidence}
    (OUT/'young-crown-check.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--app-dir',type=Path);parser.add_argument('--chromium',type=Path)
    args=parser.parse_args()
    if bool(args.app_dir)!=bool(args.chromium):parser.error('Supply both editor and Chromium paths')
    plate(author(args.app_dir,args.chromium) if args.app_dir else None)
