"""Registered terrain comparisons within the archived source domains."""
from pathlib import Path
import argparse
import gc
import hashlib
import json
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from render import Studio,HERE,save_json

def from_triangles(xyz,material):
    return {'vertices':xyz.reshape(-1,3),'faces':np.arange(xyz.size//3).reshape(-1,3),'material':material}

def crop_triangles(xyz,materials,bounds):
    low,high=bounds
    inside=((xyz[:,:,0]>=low[0])&(xyz[:,:,0]<=high[0])&(xyz[:,:,2]>=low[2])&(xyz[:,:,2]<=high[2])).all(1)
    overlap=(xyz[:,:,0].max(1)>=low[0])&(xyz[:,:,0].min(1)<=high[0])&(xyz[:,:,2].max(1)>=low[2])&(xyz[:,:,2].min(1)<=high[2])
    triangles=[xyz[inside]];names=[materials[inside]]
    for index in np.flatnonzero(overlap&~inside):
        polygon=list(xyz[index])
        for axis,limit,direction in [(0,low[0],1),(0,high[0],-1),(2,low[2],1),(2,high[2],-1)]:
            clipped=[]
            for start,end in zip(polygon,polygon[1:]+polygon[:1]):
                keep_start=direction*(start[axis]-limit)>=-1e-8
                keep_end=direction*(end[axis]-limit)>=-1e-8
                if keep_start:clipped.append(start)
                if keep_start!=keep_end:
                    t=(limit-start[axis])/(end[axis]-start[axis])
                    clipped.append(start+(end-start)*t)
            polygon=clipped
            if not polygon:break
        for k in range(1,len(polygon)-1):
            triangles.append(np.array([[polygon[0],polygon[k],polygon[k+1]]]))
            names.append(np.array([materials[index]]))
    return np.concatenate(triangles),np.concatenate(names)

def plate(left,right,title,note,draft=False):
    width,height=left.size
    out=Image.new('RGB',(width*2,height+120),'#f4f3eb');pen=ImageDraw.Draw(out)
    regular=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',18,index=0)
    bold=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',23,index=0)
    pen.text((18,8),'旧  保存原本の地形',font=bold,fill='#47534c')
    pen.text((width+18,8),'新  '+title,font=bold,fill='#245d45')
    out.paste(left,(0,50));out.paste(right,(width,50))
    pen.text((18,height+61),note,font=regular,fill='#354d42')
    pen.text((18,height+88),'同一視点・光・縮尺  ／  支持面と材の採否は別欄',font=regular,fill='#354d42')
    if draft:
        pen.rectangle((width-350,7,width-8,39),fill='#934927')
        pen.text((width-340,8),'下書き  材・背景の整合は未照合',font=regular,fill='white')
    return out

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--volcano',action='store_true')
    args=parser.parse_args()
    studio=Studio(args.inputs)
    shots={}
    sources=json.loads((HERE/'archived-site-provenance.json').read_text())
    registration_code_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    targets={
       'estuary':{'site':'estuary','title':'河口の流路と堆積棚','eye':[101,103,128],'target':[58,61,74],'fov':53},
       'coast-sand':{'site':'coast','title':'砂浜の入り江と後浜','eye':[58,87,117],'target':[27,61,81],'fov':54},
       'coast-rock':{'site':'coast','title':'岩岬と斜交する露岩','eye':[112,93,106],'target':[84,64,61],'fov':51},
       'volcano':{'site':'volcano','title':'火口の内壁と灰のくぼみ','eye':[96,100,109],'target':[53,66,65],'fov':57}
    }
    selected=['volcano'] if args.volcano else ['estuary','coast-sand','coast-rock']
    for name in selected:
        spec=targets[name];site=spec['site']
        if name=='volcano':
            olddata=studio.land.build('volcano','old')
            xyz=olddata['vertices'][olddata['faces']]
            bounds=np.array([xyz.reshape(-1,3).min(0),xyz.reshape(-1,3).max(0)])
        else:
            raw=np.load(HERE/f'archived-{name}.npz')
            xyz=raw['xyz'];olddata=from_triangles(xyz,raw['material'])
            bounds=np.array(sources[name]['world_extent_xyz_m'])
        # Compare only the horizontal domain that both archived and candidate meshes cover.
        old_bounds=np.array([xyz.reshape(-1,3).min(0),xyz.reshape(-1,3).max(0)])
        data=studio.land.build(site,'new')
        newxyz=data['vertices'][data['faces']]
        new_bounds=np.array([newxyz.reshape(-1,3).min(0),newxyz.reshape(-1,3).max(0)])
        bounds=np.array([np.maximum(old_bounds[0],new_bounds[0]),
                         np.minimum(old_bounds[1],new_bounds[1])])
        if np.any(bounds[0,[0,2]]>=bounds[1,[0,2]]):
            raise ValueError('Archived and candidate horizontal domains do not overlap')
        old_cropped,old_materials=crop_triangles(xyz,np.asarray(olddata['material']),bounds)
        new_cropped,new_materials=crop_triangles(newxyz,np.asarray(data['material']),bounds)
        olddata=from_triangles(old_cropped,old_materials)
        newdata=from_triangles(new_cropped,new_materials)
        old_cropped_bounds=np.array([old_cropped.reshape(-1,3).min(0),old_cropped.reshape(-1,3).max(0)])
        new_cropped_bounds=np.array([new_cropped.reshape(-1,3).min(0),new_cropped.reshape(-1,3).max(0)])
        domain_error=float(np.max(np.abs(old_cropped_bounds[:,[0,2]]-new_cropped_bounds[:,[0,2]])))
        if domain_error>1.e-5:
            raise ValueError('Registered old and candidate domains differ')
        registration={
            'compare_code':'render/compare_sites.py','compare_code_sha256':registration_code_sha,
            'old_source_extent_xyz_m':old_bounds.tolist(),'new_source_extent_xyz_m':new_bounds.tolist(),
            'common_domain_xz_m':bounds[:,[0,2]].tolist(),
            'old_display_extent_xz_m':old_cropped_bounds[:,[0,2]].tolist(),
            'new_display_extent_xz_m':new_cropped_bounds[:,[0,2]].tolist(),
            'maximum_domain_difference_m':domain_error,
            'old_removed_margin_xz_m':[(bounds[0]-old_bounds[0])[[0,2]].tolist(),
                                       (old_bounds[1]-bounds[1])[[0,2]].tolist()],
            'old_triangles':len(old_cropped),'new_triangles':len(new_cropped),
            'scale':1,'source_geometry_reauthored':False
        }
        source=sources.setdefault(name,{'archive_metadata':'../terrain/volcano-native-old-source.json'})
        source['comparison_registration']=registration
        flat=name=='volcano'
        oldmesh=studio.terrain_mesh(site,'old',flat=flat,data=olddata)
        newmesh=studio.terrain_mesh(site,'new',flat=flat,data=newdata)
        for mode in ('clay','textured'):
            panes=[]
            for version,mesh in [('old',oldmesh),('new',newmesh)]:
                im,metadata=studio.render(site,version,spec['eye'],spec['target'],spec['fov'],960,540,mode,terrain_only=True,flat=flat,mesh_override=mesh)
                filename=f'{name}-registered-{mode}-{version}.jpg'
                im.save(HERE/filename,quality=94,subsampling=0)
                panes.append(im)
                shots[filename]={**metadata,'site':site,'version':version,'source_domain_m':(old_bounds if version=='old' else new_bounds).tolist(),'comparison_registration':registration,'registration':'rigid transform and common-domain crop, scale one','terrain_only':True,
                                 'status':'shape-comparable' if mode=='clay' else 'draft-pigment-and-background-registration',
                                 'fixed_reference':'a3666fbce4d9f1d0612d43ef12b9989d7c8271ca'}
            note='旧新共通の表示域で形を比較。水・植生・空の仕様は別担当参照。'
            plate(*panes,spec['title'],note,mode=='textured').save(HERE/f'{name}-registered-{mode}.jpg',quality=94,subsampling=0)
        del oldmesh,newmesh,olddata,newdata,xyz,newxyz,old_cropped,new_cropped
        gc.collect()
        print(name,flush=True)
    file=HERE/'registered-shot-manifest.json'
    prior=json.loads(file.read_text()) if file.exists() else {}
    prior.update(shots);save_json(file,prior)
    save_json(HERE/'archived-site-provenance.json',sources)

if __name__=='__main__':main()
