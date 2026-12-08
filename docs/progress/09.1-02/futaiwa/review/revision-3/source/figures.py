"""Render revision 3 from the public Futaiwa inputs. Does not start a game."""
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
HERE=Path(__file__).resolve().parent
REVIEW=HERE.parents[1]
sys.path[:0]=[str(REVIEW/'source'),str(REVIEW/'revision-2/source')]
from render import camera, layer, terrain, ground_height
from model import Model, revised_trees
from surface import world_fields, paint_ground
from leaf_coverage import frame_layers
from thickness import inner_groups, LEAF_IDS, swatch
from finish import finish

def draw(cam,groups):
    for pts,m in groups:layer(cam,pts,m)
def save(cam,out):
    Image.fromarray(cam['col']).save(out)
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def projected(group,cam):
    pts=group[0]
    # Exclude only fully behind-camera batches before exact five-plane clipping.
    total=0.
    h,w=cam['depth'].shape
    for a in range(0,len(pts),8192):
        p=pts[a:a+8192]
        rel=p-cam['eye']
        z=rel@cam['basis'][:,2]
        x=rel@cam['basis'][:,0]
        y=rel@cam['basis'][:,1]
        f=cam['focal']
        inside=(z.max(1)>=.1)&((x*f+z*w/2).max(1)>=0)&((-x*f+z*w/2).max(1)>=0)&((y*f+z*h/2).max(1)>=0)&((-y*f+z*h/2).max(1)>=0)
        if inside.any():total+=frame_layers(p[inside],cam['eye'],cam['basis'],f,w,h)
    return total

class BareWood(Model):
    def crown(self,*args):
        pass

def main():
    arg=argparse.ArgumentParser(description=__doc__)
    for key in ('repo','geometry','plants','out'):arg.add_argument('--'+key,type=Path,required=True)
    args=arg.parse_args()
    out=args.out
    out.mkdir(parents=True,exist_ok=True)
    config=read(REVIEW/'source/scene.json')
    settings=read(REVIEW/'revision-2/source/settings.json')
    root=args.repo/'docs/progress'
    base=root/'09.1-02/futaiwa'
    basin=dict(np.load(root/'09.1-01/futaiwa/terrain/basin.npz'))
    trees=json.loads(np.load(base/'meadow/plants/source-inputs-delta.npz')['f4'].tobytes())['objects']
    interval=read(base/'foot/wood/model/interval.json')
    hashes=read(base/'foot/photos/R/camera.json')['geo']['sha256']
    land=terrain(basin)
    common=[land]
    leaves=[]
    for name in ('flowers','grass','floor','shrubs','herbs','wood','leaves'):
        a=np.load(args.geometry/(name+'.npy'),mmap_mode='r')
        assert hashlib.sha256(a).hexdigest()==hashes[name]
        pts,m=a[:,:3].reshape(-1,3,3),a[::3,8].astype('i2')
        if name in ('wood','leaves'):
            isleaf=np.isin(m,LEAF_IDS)
            common.append((pts[~isleaf],m[~isleaf]))
            leaves.append((pts[isleaf],swatch(m[isleaf])))
            if name=='wood':wood=a
        else:common.append((pts,m))
    extra,counts=inner_groups(wood,trees,interval)
    bundles=[leaves,[extra[0]],[extra[1]]]
    variants=('A','M','H')
    metrics={'triangles':{},'mean_layers':{},'additional_terminals':dict(M=counts[0],H=sum(counts))}
    total=0
    for label,part in zip(variants,bundles):
        total+=sum(len(p) for p,_ in part)
        metrics['triangles'][label]=total
    def height(x,z):return ground_height(basin,x,z)
    for view,pose in config['views'].items():
        eye=pose['eye'].copy()
        if eye[1] is None:eye[1]=height(eye[0],eye[2])+1.62
        cam=camera(eye,pose['target'],{**config,'size':settings['leaf_size']})
        draw(cam,common)
        coverage=0.
        metrics['mean_layers'][view]={}
        for label,part in zip(variants,bundles):
            draw(cam,part)
            save(cam,out/(view+'-'+label+'.png'))
            coverage+=sum(projected(g,cam) for g in part)
            metrics['mean_layers'][view][label]=round(coverage,4)
        ref=np.asarray(Image.open(REVIEW/'revision-2/images'/(view+'-A.png')).convert('RGB'))
        assert np.array_equal(ref,np.asarray(Image.open(out/(view+'-A.png')))),view
    lo,hi=interval['replace_rows']
    for key in config['veterans']:
        tree=trees[key]
        a,b=tree['new']
        delta=1398-(hi-lo)
        a+=delta if a>=hi else 0
        b+=delta if b>=hi else 0
        rows=wood[a:b];rows=rows[np.isin(rows[:,8],[8,9,10])]
        center=np.array(tree['origin'])
        extra_p,extra_m=revised_trees({key:tree},config,height,True,BareWood())
        cam=camera([2.2,6.3,12],[0,6.3,0],{**config,'size':[300,300]})
        floor=Model()
        floor.quad([0,-.04,0],[10,0,0],[0,0,6],7)
        for y in range(16):floor.quad([-3.7,y,0],[.13,0,0],[0,.026,0],9)
        draw(cam,[floor.arrays(),((rows[:,:3].reshape(-1,3,3)-center).astype('f4'),rows[::3,8].astype('i2'))])
        save(cam,out/(key+'-base.png'))
        draw(cam,[((extra_p-center).astype('f4'),extra_m)])
        save(cam,out/(key+'-tall.png'))
    orig=common+leaves
    shade_center=np.array([56.,74.,64.])
    shadow=camera(shade_center+600*np.array(config['sun']),shade_center,{**config,'size':[1280,1280],'vfov':18})
    draw(shadow,orig)
    roles=np.load(base/'materials/edge-fields.npz')['code']
    plants=np.load(args.plants)
    fields=world_fields(basin,roles,dict(np.load(base/'materials/generated/fields.npz')),plants,settings['sites'])
    fields,metrics['changed_surface_texels']=finish(basin,roles,plants,fields,settings['sites'])
    for key,site in settings['sites'].items():
        ex,ez=site['eye'];tx,tz=site['target']
        cam=camera([ex,height(ex,ez)+1.62,ez],[tx,height(tx,tz),tz],{**config,'size':settings['size']})
        draw(cam,[land])
        maps=paint_ground(cam,basin,fields,shadow)
        depth=cam['depth'].copy()
        draw(cam,orig[1:])
        visible=cam['depth']>depth
        for variant in ('before','after'):
            rgb=maps[variant+'-normal']
            rgb[visible]=cam['col'][visible]
            img=Image.fromarray(rgb)
            img.save(out/(key+'-'+variant+'.png'))
            img.crop((272,170,544,340)).resize(img.size,Image.Resampling.NEAREST).save(out/(key+'-'+variant+'-crop.png'))
        assert np.array_equal(np.asarray(Image.open(out/(key+'-before.png'))),np.asarray(Image.open(REVIEW/'revision-2/images'/(key+'-before.png'))))
        assert not np.array_equal(maps['before-normal'],maps['after-normal'])
    (out.parent/'metrics.json').write_text(json.dumps(metrics,indent=2)+'\n')
if __name__=='__main__':main()
