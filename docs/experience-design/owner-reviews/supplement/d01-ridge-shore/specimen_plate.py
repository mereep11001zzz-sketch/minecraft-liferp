"""Four registered models in the same orthographic camera and one texel review strip."""
import json
import shutil
import tempfile
from pathlib import Path
import os
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from coast_scene import HERE,DESIGN
sys.path.insert(0,str(HERE.parent/'d01'))
from tree_angles import load_saved_renderer
from coast_model import textures

def main(plant_dir):
    trees=DESIGN/'review-sources/tree-revision'
    background=(234,237,228);panel=Image.new('RGB',(1400,480),background)
    draw=ImageDraw.Draw(panel)
    font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',22,index=0)
    for metres in (0,2,4,6,8,10):
        y=447-metres*23
        draw.line((0,y,1400,y),fill=(207,216,202),width=1)
        draw.text((4,y-25),str(metres)+' m',font=font,fill=(52,80,63))
    info=json.loads((trees/'specimens.json').read_text())
    choices=[('T076-121','尾根のマツ'),('T061-094','川辺のハンノキ'),('T043-010','若マツ・37頁右'),('coast127','海岸の成木 127')]
    with tempfile.TemporaryDirectory() as td:
        t=Path(td);lib=load_saved_renderer(t)
        import shutil
        # The archived reader resolves native textures directly from these models.
        local=t/'models';local.mkdir()
        for key,_ in choices:
            src=HERE/'coast127.bbmodel' if key=='coast127' else (HERE.parent/'d01/T043-010-crown.bbmodel' if key=='T043-010' else trees/(key+'.bbmodel'))
            shutil.copy(src,local/(key+'.bbmodel'))
        lib.OUT=local
        for i,(key,label) in enumerate(choices):
            pts,tex,_,_=lib.readmodel(key);w,h=345,445
            fw=np.array([.29,.0,.957]);fw/=np.linalg.norm(fw)
            right=np.cross([0.,1.,0.],fw);right/=np.linalg.norm(right)
            lateral=pts[:,:,:3].reshape(-1,3)@right
            scale=23.
            assert np.ptp(lateral)*scale < w-15
            target=(lateral.min()+lateral.max())/2*right+np.array([0.,(h/2-4)/scale,0.])
            cam=lib.makecam(target-fw*1000,target,45,w,h);cam[13]=scale
            x0=27+i*342;y0=7
            rgb=np.array(panel.crop((x0,y0,x0+w,y0+h))).copy()
            depth=np.zeros((h,w),'f');mat=np.full((h,w),-1,'i2');a=np.ascontiguousarray(pts,'f')
            lib.lib(a.ctypes.data,a.size//15,tex.ctypes.data,w,h,cam.ctypes.data,depth.ctypes.data,mat.ctypes.data,rgb.ctypes.data)
            panel.paste(Image.fromarray(rgb),(x0,y0));draw.text((x0+10,451),label,font=font,fill=(29,65,48))
    panel.save(HERE/'registered-trees.jpg',quality=94,subsampling=0)
    # Compare physical texels, using nearest resampling; transparent cells reveal paper.
    bark=np.array(Image.open(trees/'textures/pine-bark.png').convert('RGBA'))
    coastal=textures()[0]
    c=np.load(Path(plant_dir)/'plant-rgba.npy')
    origin=[(bark[40:56,40:56],'幹の樹皮'),(coastal[:16,:16],'海岸の樹皮'),(c[0,20:36,20:36],'束草 C・葉'),(c[6,20:36,20:36],'輪花 C・花弁')]
    board=Image.new('RGB',(1400,140),(247,247,240));pen=ImageDraw.Draw(board)
    for i,(im,label) in enumerate(origin):
        im=Image.fromarray(im).resize((112,112),Image.Resampling.NEAREST);x=i*350+20
        board.paste(im,(x,14),im);pen.text((x+125,51),label,font=font,fill=(34,65,48))
    board.save(HERE/'material-cells.png')
    plants_src=DESIGN.parent/'progress/09.1-02/futaiwa/meadow/plants'
    sys.path.insert(0,str(plants_src))
    from specimens8 import plant_scene
    from plants8 import apply_atlas
    cfield=np.load(DESIGN.parent/'progress/09.1-01/futaiwa/terrain/basin.npz')['corners']
    table=np.load(Path(plant_dir)/'plants.npz')
    native_atlas=apply_atlas(np.zeros((1,64,64,4),'u1'))
    triple=Image.new('RGB',(1101,312),(242,243,233));registered=[]
    for i,(kind,select,aim) in enumerate([
       ('grass',table['grass'][:,14]>=3,(76.5,121.5)),
       ('grass',table['grass'][:,14]<=2,(61.5,94.5)),
       ('flowers',(table['flowers'][:,12]==2)&(table['flowers'][:,5]==0),(61.5,94.5))]):
        tab=table[kind];ids=np.flatnonzero(select);who=ids[np.argmin(np.linalg.norm(tab[ids,:2]-aim,axis=1))]
        tris=np.load(Path(plant_dir)/(kind+'.npy'),mmap_mode='r').reshape(-1,3,15)
        owners=np.load(Path(plant_dir)/(kind+'-owners.npy'));pic,height=plant_scene(tris[owners==who],tab[who],cfield,native_atlas)
        triple.paste(pic,(i*367,0));registered.append({'kind':kind,'plant_index':int(who),'x_z_m':tab[who,:2].round(5).tolist(),'height_m':height})
    triple.save(HERE/'registered-plants.jpg',quality=95,subsampling=0)
    (HERE/'registered-plants.json').write_text(json.dumps(registered,indent=2)+'\n')
if __name__=='__main__':main(sys.argv[1])
