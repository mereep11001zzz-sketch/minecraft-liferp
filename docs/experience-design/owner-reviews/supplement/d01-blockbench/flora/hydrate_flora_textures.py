"""Restore external vegetation reference pixels for local viewing; do not commit PNGs.

Usage: python hydrate_flora_textures.py --atlas /path/to/verified/atlas.npy
The default output is ../materials. Use --out for an isolated review folder.
"""
from pathlib import Path
import argparse
import base64
import hashlib
import io
import json
import numpy as np
from PIL import Image

HERE=Path(__file__).resolve().parent
REPO=HERE.parents[5]
DESIGN=REPO/'docs/experience-design'
SOURCES={
 'pine':DESIGN/'review-sources/tree-revision/T076-121.bbmodel',
 'alder':DESIGN/'review-sources/tree-revision/T061-094.bbmodel',
 'coast':DESIGN/'owner-reviews/supplement/d01-ridge-shore/coast127.bbmodel',
}


def digest(data):return hashlib.sha256(data).hexdigest()


def hydrate(atlas_path,out):
    atlas=np.load(atlas_path,allow_pickle=False)
    if atlas.shape!=(216,64,64,4) or atlas.dtype!=np.uint8:
        raise ValueError('Use the verified adopted 216-layer RGBA atlas')
    expected=json.loads((REPO/'docs/progress/09.1-02/futaiwa/materials/expected.json').read_text())['atlas_rgba_sha256']
    if digest(atlas.tobytes())!=expected:raise ValueError('Accepted atlas pixels differ')
    out.mkdir(parents=True,exist_ok=True)
    rows=[]
    for kind,path in SOURCES.items():
        doc=json.loads(path.read_text())
        for index,suffix in [(0,'bark'),(1,'leaf')]:
            raw=base64.b64decode(doc['textures'][index]['source'].split(',',1)[1])
            image=Image.open(io.BytesIO(raw)).convert('RGBA')
            name=f'flora-{kind}-{suffix}.png'
            (out/name).write_bytes(raw)
            rows.append({'file':name,'source':str(path.relative_to(REPO)),'source_sha256':digest(path.read_bytes()),
                         'source_texture_index':index,'png_sha256':digest(raw),'rgba_sha256':digest(np.array(image).tobytes()),
                         'pixel_changes':False,'redistribution':'external local hydration; no new pixel file committed'})
    for name,index in [('flora-j-bark.png',9),('flora-end-grain.png',30)]:
        pixels=np.tile(atlas[index],(4,4,1))
        stream=io.BytesIO();Image.fromarray(pixels).save(stream,format='PNG')
        (out/name).write_bytes(stream.getvalue())
        rows.append({'file':name,'source':'verified adopted atlas.npy','atlas_rgba_sha256':expected,'material_id':index,
                     'tile_repeat':[4,4],'pixel_rescale':False,'rgba_sha256':digest(pixels.tobytes()),
                     'redistribution':'vanilla-derived reference; do not commit PNG'})
    windows=json.loads((HERE/'mass-uv.json').read_text())['materials']
    for kind,registry in windows.items():
        source=atlas[12 if kind in ('pine','coast') else 13]
        pixels=np.zeros((256,256,4),'u1')
        mask_rows={}
        for index,(key,r) in enumerate(registry.items()):
            x,y=r['uv_origin'];w,h,p=r['width'],r['height'],r['pattern']
            yy,xx=np.mgrid[:h,:w]
            patch=source[(yy+index*7)%64,(xx+index*11)%64].copy()
            masks=np.zeros((h,w),'u1');runs=[]
            for row in range(h):
                top=min(row,h-1-row)
                corner=3 if top==0 else 2 if top<3 else 0
                left=corner+((row//3+p)%3==0)
                right=w-corner-((row//4+p)%3==1)
                if right>left:masks[row,left:right]=255
                runs.append([int(left),int(right)])
            patch[:,:,3]=np.minimum(patch[:,:,3],masks)
            pixels[y:y+h,x:x+w]=patch
            mask_rows[key]=runs
        name=f'flora-{kind}-mass.png'
        stream=io.BytesIO();Image.fromarray(pixels).save(stream,format='PNG');(out/name).write_bytes(stream.getvalue())
        rows.append({'file':name,'source':'verified adopted atlas.npy','atlas_rgba_sha256':expected,
                     'color_material_id':12 if kind in ('pine','coast') else 13,'color_pixels_redrawn':False,
                     'new_alpha_only':'own integer-pixel edge masks in mass-uv.json and below',
                     'mask_scanline_intervals':mask_rows,'rgba_sha256':digest(pixels.tobytes()),
                     'redistribution':'vanilla-derived color, local hydration only; mask recipe is original'})
    return {'atlas_rgba_sha256':expected,'textures':rows,'J_render_limit':'Base material 9 is a comparison texture. Full historical GLSL bark layers 176-184 are not encoded by this single image; never claim prior J render pixel identity.'}


def main():
    p=argparse.ArgumentParser();p.add_argument('--atlas',type=Path,required=True);p.add_argument('--out',type=Path,default=HERE.parent/'materials');p.add_argument('--manifest',type=Path,default=HERE/'texture-provenance.json')
    a=p.parse_args();result=hydrate(a.atlas,a.out)
    a.manifest.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('Hydrated',len(result['textures']),'external images to',a.out)


if __name__=='__main__':main()
