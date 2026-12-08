"""Field review on the fixed Futaiwa basin and its seven verified vegetation arrays."""
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE=Path(__file__).resolve().parent
BASE=HERE.parents[1]/'source'
sys.path.insert(0,str(BASE))
from model import Model, revised_trees
from render import camera, layer, terrain, ground_height
from profiles import profiles
from leaves import ForkedCrown
from surface import world_fields, paint_ground

def save(arr,path):
    Image.fromarray(arr).convert('RGB').save(path,optimize=True)

def copied(cam):
    return {**cam,'col':cam['col'].copy(),'depth':cam['depth'].copy()}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('repo','geometry','plants','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args()
    out=args.out
    out.mkdir(exist_ok=True,parents=True)
    config=json.loads((BASE/'scene.json').read_text())
    edit=json.loads((HERE/'settings.json').read_text(encoding='utf-8'))
    base=args.repo/'docs/progress/09.1-02/futaiwa'
    basin=dict(np.load(args.repo/'docs/progress/09.1-01/futaiwa/terrain/basin.npz'))
    records=json.loads(np.load(base/'meadow/plants/source-inputs-delta.npz')['f4'].tobytes())['objects']
    hashes=json.loads((base/'foot/photos/R/camera.json').read_text(encoding='utf-8'))['geo']['sha256']
    geom={}
    for k in ['wood','leaves','flowers','grass','floor','shrubs','herbs']:
        a=np.load(args.geometry/(k+'.npy'),mmap_mode='r')
        assert hashlib.sha256(a).hexdigest()==hashes[k],k
        geom[k]=a[:,:3].reshape(-1,3,3),a[::3,8].astype('i2')
    land=terrain(basin)
    height=lambda x,z:ground_height(basin,x,z)
    groups=[land]+[geom[k] for k in ['flowers','grass','floor','shrubs','herbs']]
    orig=[]
    for k in ['wood','leaves']:
        pts,m=geom[k]
        isleaf=np.isin(m,[11,12,13,23,24,25])
        groups.append((pts[~isleaf],m[~isleaf]))
        # All leaf columns use the same species swatches and projection.
        orig.append((pts[isleaf],np.where(m[isleaf]<20,m[isleaf]-11,m[isleaf]-23).astype('i2')+220))
    def make(veterans,revision):
        return revised_trees(records,config,height,veterans,ForkedCrown() if revision else Model())
    versions={'A':orig,'B':[make(False,False)],'D':[make(False,True)],
              'B5':[make(True,False)],'D5':[make(True,True)]}
    def shoot(pose,size,clay=False):
        eye=pose['eye'].copy()
        if eye[1] is None:
            eye[1]=height(eye[0],eye[2])+1.62
        return camera(eye,pose['target'],{**config,'size':size},clay)
    def paint(cam,seq,opaque=False):
        for pts,m in seq:
            layer(cam,pts,np.full_like(m,9) if opaque else m)
    from leaf_coverage import frame_layers
    overlap={}
    for view,pose in config['views'].items():
        for clay in ([True,False] if view=='up' else [False]):
            common=shoot(pose,edit['leaf_size'],2 if clay else False)
            if not clay:
                overlap[view]={}
                for key in ('B','D'):
                    pts=versions[key][0][0]
                    overlap[view][key]=round(float(frame_layers(pts,common['eye'],common['basis'],
                        common['focal'],*edit['leaf_size'])),4)
            paint(common,groups,clay)
            for name,group in versions.items():
                if name.endswith('5') and view!='ground':continue
                cam=copied(common)
                paint(cam,group,clay)
                save(cam['col'],out/(view+'-'+name+('-plain' if clay else '')+'.png'))
    # Show a single, full-sized terminal from below without neighbouring crowns.
    anchor=records['T044-079']['anchors'][0]
    seg=records['T044-079']['segments'][anchor['parent']]
    direction=np.array(seg['end'])-seg['start']
    for name,mesh in [('B',Model()),('D',ForkedCrown())]:
        mesh.prism(-direction,[0,0,0],.13,.065,9)
        mesh.crown([0,0,0],1.8,'oak',0,config['crown'],direction)
        cam=camera([-.60,-2.48,.72],[0,0,0],{**config,'size':[520,325],'vfov':54},2)
        paint(cam,[mesh.arrays()],True)
        save(cam['col'],out/('terminal-'+name+'.png'))
    # Use the same archive-ID selection and metre ruler with the revised leaf shape.
    def revised_profile(rec,cfg,g,v):
        return revised_trees(rec,cfg,g,v,ForkedCrown())
    profiles(config,out,records,geom['wood'],height,revised_profile)

    census={k:int(sum(np.isin(m,[220,221,222]).sum() for _,m in seq)) for k,seq in versions.items()}
    fields=world_fields(basin,np.load(base/'materials/edge-fields.npz')['code'],
                       dict(np.load(base/'materials/generated/fields.npz')),np.load(args.plants),edit['sites'])
    # Offline near-parallel light camera with fixed bias; only land receivers are shaded.
    target=np.array([56.,74.,64.])
    shadow=camera(target+600*np.array(config['sun']),target,{**config,'size':[1280,1280],'vfov':18})
    paint(shadow,groups+orig)
    stats={}
    for key,site in edit['sites'].items():
        ex,ez=site['eye']
        tx,tz=site['target']
        cam=camera([ex,height(ex,ez)+1.62,ez],[tx,height(tx,tz),tz],{**config,'size':edit['size']})
        paint(cam,[land])
        layers=paint_ground(cam,basin,fields,shadow)
        land_depth=cam['depth'].copy()
        paint(cam,groups[1:]+orig)
        foliage=cam['depth']>land_depth
        for version in ('before','after'):
            rgb=layers[version+'-normal']
            rgb[foliage]=cam['col'][foliage]
            save(rgb,out/(key+'-'+version+'.png'))
            h,w=rgb.shape[:2]
            crop=Image.fromarray(rgb).crop((w//2-136,h//2-85,w//2+136,h//2+85))
            crop.resize((w,h),Image.Resampling.NEAREST).save(out/(key+'-'+version+'-crop.png'))
        delta=np.any(layers['before-normal']!=layers['after-normal'],axis=2)
        stats[key]={'changed_visible_pixels':int(delta.sum()),'frame_pixels':int(delta.size),
                    'eye_y':float(cam['eye'][1]),'target_y':float(height(tx,tz))}
        if key=='slope':
            for mode in ('no-shadow','flat-shadow','flat','unlit','material-unlit'):
                rgb=layers['before-'+mode]
                rgb[foliage]=cam['col'][foliage]
                save(rgb,out/('diagnostic-'+mode+'.png'))
    cam=shoot(edit['overview'],[1056,660])
    paint(cam,groups+orig)
    pic=Image.fromarray(cam['col'])
    pen=ImageDraw.Draw(pic)
    def loc(x,z):
        p=(np.array([x,height(x,z)+.04,z])-cam['eye'])@cam['basis']
        return (528+cam['focal']*p[0]/p[2],330-cam['focal']*p[1]/p[2])
    for idx,(key,site) in enumerate(edit['sites'].items(),1):
        tx,tz=site['target']
        line=[loc(tx+site['radius']*np.cos(t),tz+site['radius']*np.sin(t)) for t in np.linspace(0,2*np.pi,90)]
        color=['#ffe28a','#ffad81','#aae6ec'][idx-1]
        pen.line(line,fill='#283d35',width=5)
        pen.line(line,fill=color,width=3)
        x,y=loc(tx,tz)
        dx,dy=[(105,-90),(-115,68),(120,90)][idx-1]
        pen.line([(x,y),(x+dx,y+dy)],fill=color,width=3)
        pen.ellipse([x+dx-16,y+dy-16,x+dx+16,y+dy+16],fill='#25392f',outline=color,width=2)
        pen.text((x+dx,y+dy),str(idx),font=ImageFont.load_default(size=20),anchor='mm',fill='white')
    pic.save(out/'overview.png')
    (out.parent/'metrics.json').write_text(json.dumps({'leaf_triangles':census,'mean_projected_layers':overlap,'sites':stats},indent=2)+'\n')
if __name__=='__main__':
    main()
