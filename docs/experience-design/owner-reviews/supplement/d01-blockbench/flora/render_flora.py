"""Compare exact saved flora sources under the parent's fixed review renderer."""
from pathlib import Path
import hashlib, importlib.util,json,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent
FIG=HERE/'figures';FIG.mkdir(exist_ok=True)
WORK=HERE/'_work';WORK.mkdir(exist_ok=True)
COPY=WORK/'models';COPY.mkdir(exist_ok=True)
spec=importlib.util.spec_from_file_location('d01_review',HERE.parent/'render-review.py');r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
review=r.Review()
font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',27)
small=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',22)
titles={'ridge-pine':'尾根マツ / 採用J＋新しい上部','young-pine-a':'若マツ / 狭い樹冠と不均等な枝','alder-bank-a':'河岸ハンノキ / 二又と空の窓','coast-pine-a':'海岸マツ / 陸側へ張る低い樹冠'}
manifest=[]
for name,title in titles.items():
 models={}
 for variant in ['planes','mass']:
  src=HERE/f'{name}-{variant}.bbmodel';dst=COPY/src.name;dst.write_bytes(src.read_bytes())
  doc=json.loads(src.read_text());origin=np.asarray(doc.get('unhandled_root_fields',{}).get('local_origin_m',[0,0,0]))
  models[variant]=review.model(dst,offset=-origin)
 a=models['mass'];low=a[:,:,:3].min((0,1));high=a[:,:,:3].max((0,1));center=(low+high)/2
 cameras={'side':{'eye':center+np.array([11.,1.7,19.]),'target':center,'ortho':16.,'fov':60},
          'under':{'eye':np.array([center[0]+2.,1.62,center[2]+8.5]),'target':center,'ortho':None,'fov':70}}
 sheet=Image.new('RGB',(2560,1450),(239,241,238));draw=ImageDraw.Draw(sheet);draw.text((24,12),title,font=font,fill='#1b2a2e')
 draw.text((24,55),'A: 平面中心 / B: 葉群＋平面。原本・同じ幹枝・光を固定。採否未確定、実機未検証。',font=small,fill='#35484c')
 records=[]
 for row,(camera_name,camera) in enumerate(cameras.items()):
  for col,(variant,mode) in enumerate([('planes','clay'),('mass','clay'),('planes','textured'),('mass','textured')]):
   im,meta=review.image(models[variant],camera['eye'],camera['target'],fov=camera['fov'],width=640,height=640,mode=mode,ortho=camera['ortho'])
   filename=f'{name}-{camera_name}-{variant}-{mode}.png';im.save(FIG/filename)
   meta.update({'image':filename,'source_original':f'{name}-{variant}.bbmodel','original_sha256':hashlib.sha256((HERE/f'{name}-{variant}.bbmodel').read_bytes()).hexdigest(),'hydrated_texture_paths_only':True,'adoption':'pending','runtime':'unverified'})
   (FIG/filename.replace('.png','.json')).write_text(json.dumps(meta,ensure_ascii=False,indent=2,default=lambda x:float(x))+'\n')
   records.append(meta)
   x,y=col*640,105+row*670
   draw.text((x+15,y),f'{"横" if row==0 else "目高1.62mの見上げ"} / {"A" if variant=="planes" else "B"} / {"無地" if mode=="clay" else "材"}',font=small,fill='#1b2a2e')
   sheet.paste(im,(x,y+30))
 sheet.save(FIG/f'{name}-comparison.jpg',quality=94,subsampling=0)
 manifest.append({'specimen':name,'sheet':f'{name}-comparison.jpg','cameras':{k:{x:(v.tolist() if hasattr(v,'tolist') else v) for x,v in c.items()} for k,c in cameras.items()},'images':[v['image'] for v in records]})
(FIG/'index.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('Saved',len(manifest),'species comparisons')
