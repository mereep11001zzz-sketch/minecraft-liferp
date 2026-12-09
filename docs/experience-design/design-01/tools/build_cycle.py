"""Design-only quantity specimens. Build native BBMODEL, then render those saved meshes.
No Minecraft code, operation, save/reentry test, or natural-slope stability claim.
"""
from pathlib import Path
import os,sys,json,hashlib,importlib.util,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.spatial import ConvexHull
HERE=Path(__file__).resolve().parent
OUT=HERE.parent
sys.path.insert(0,str(HERE))
import build_models as bm
SRC=OUT/'material-cycle.json'
DATA=json.loads(SRC.read_text())
FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
BOLD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
COL={'ink':'#20313b','muted':'#52656c','border':'#ccd7d6','back':'#f3f5f2','native':'#bba482','fill':'#cbb78a','pile':'#9b957c','support':'#26875b'}
EYE=np.array([5.7,4.6,8.0]);TARGET=np.array([1.55,.15,.45]);ORTHO=4.5
MAT={'soil_dry':('dirt','coarse_dirt','coarse_dirt'),'sand':('sand','sand','sand'),'gravel':('gravel','gravel','gravel'),'stone':('stone','gravel','gravel')}

def font(n,bold=False):return ImageFont.truetype(BOLD if bold else FONT,n)
def text(d,xy,s,n=28,fill=None,bold=False):d.text(xy,str(s),font=font(n,bold),fill=fill or COL['ink'])
def kg(v):return f'{v:g}'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def wrap(s,n):return [s[i:i+n]for i in range(0,len(s),n)]

def prism(name,x0,x1,z0,z1,y0,y1,tx):
 return bm.rect_body(name,x0,x1,z0,z1,y0,y1,tx)

def layered_ground(mid,s):
 native,loose,fill=MAT[mid];top=float(s['surface_y_in_test_column_m']);bottom=-1.
 g=bm.Mesh(mid+'--source-ground','ledger: original_ground plus backfilled_ground; one nonoverlapping exterior')
 bands=[(bottom,top,bm.M[native])]
 if s['backfill_thickness_m']>0:bands=[(bottom,-.5,bm.M[native]),(-.5,top,bm.M[fill])]
 g.face([[0,bottom,0],[1,bottom,0],[1,bottom,1],[0,bottom,1]],bm.M[native])
 g.face([[0,top,0],[0,top,1],[1,top,1],[1,top,0]],bands[-1][2])
 for low,high,tx in bands:
  g.face([[0,low,0],[0,high,0],[1,high,0],[1,low,0]],tx)
  g.face([[1,low,1],[1,high,1],[0,high,1],[0,low,1]],tx)
  g.face([[0,low,1],[0,high,1],[0,high,0],[0,low,0]],tx)
  g.face([[1,low,0],[1,high,0],[1,high,1],[1,low,1]],tx)
 return g

def tri_prism(name,x0,x1,z0,z1,y0,h,tx,ridge=None):
 r=(x0+x1)/2 if ridge is None else ridge
 a=[x0,y0,z0];b=[r,y0+h,z0];c=[x1,y0,z0]
 A=[x0,y0,z1];B=[r,y0+h,z1];C=[x1,y0,z1]
 g=bm.Mesh(name,'ledger: loose_in_world; closed accounting triangular prism, not angle of repose')
 for face in [[a,b,c],[A,C,B],[a,A,B,b],[b,B,C,c],[a,c,C,A]]:g.face(face,tx)
 return g

def container():
 # One hollow, closed shell; empty independent of held quantity. Material is presentation only.
 x0,x1,z0,z1,y0,y1=2.65,3.30,.15,.85,0,.625;t=.0625
 g=bm.Mesh('inventory-container--display-only','presentation container: not ledger material; size never converts to mass')
 o0=[[x0,y0,z0],[x1,y0,z0],[x1,y0,z1],[x0,y0,z1]]
 o1=[[x0,y1,z0],[x1,y1,z0],[x1,y1,z1],[x0,y1,z1]]
 i0=[[x0+t,y0+t,z0+t],[x1-t,y0+t,z0+t],[x1-t,y0+t,z1-t],[x0+t,y0+t,z1-t]]
 i1=[[x0+t,y1,z0+t],[x1-t,y1,z0+t],[x1-t,y1,z1-t],[x0+t,y1,z1-t]]
 g.face(o0,bm.M['clay']);g.face(list(reversed(i0)),bm.M['clay'])
 for k in range(4):
  j=(k+1)%4
  g.face([o0[k],o1[k],o1[j],o0[j]],bm.M['clay'])
  g.face([i0[k],i0[j],i1[j],i1[k]],bm.M['clay'])
  g.face([o1[k],i1[k],i1[j],o1[j]],bm.M['clay'])
 return g

def volume(element):
 v=element['vertices'];total=0.
 for f in element['faces'].values():
  p=np.array([v[k]for k in f['vertices']],float)/16
  for k in range(1,len(p)-1):total+=np.dot(p[0],np.cross(p[k],p[k+1]))/6
 return abs(total)

def sections_from_model(doc,exclude='container'):
 result=[]
 for e in doc['elements']:
  if exclude in e['name']:continue
  pts=[]
  for f in e['faces'].values():
   v=np.array([e['vertices'][k] for k in f['vertices']],float)/16
   for p,q in zip(v,np.roll(v,-1,axis=0)):
    if (p[2]-.5)*(q[2]-.5)<0:
     a=p+(q-p)*((.5-p[2])/(q[2]-p[2]));pts.append(a[:2])
    if abs(p[2]-.5)<1e-9:pts.append(p[:2])
  if len(pts)>2:
   pts=np.unique(np.round(pts,8),axis=0)
   if len(pts)>2:pts=pts[ConvexHull(pts).vertices]
   result.append((e['name'],pts))
 return result

def draw_section(im,doc,rect,labels=True):
 d=ImageDraw.Draw(im);x,y,w,h=rect
 scale=min(w/3.5,(h-55)/2.8);ox=x+25;oy=y+28+1.6*scale
 def tr(p):return(ox+p[0]*scale,oy-p[1]*scale)
 # Dotted original 1m3 outline: annotation, never additional model geometry.
 for yy in [-1,0]:
  a,b=tr([0,yy]),tr([1,yy]);
  for xx in np.arange(a[0],b[0],10):d.line([(xx,a[1]),(min(xx+5,b[0]),a[1])],fill='#859394',width=2)
 for xx in [0,1]:
  a,b=tr([xx,-1]),tr([xx,0]);
  for yy in np.arange(b[1],a[1],10):d.line([(a[0],yy),(a[0],min(yy+5,a[1]))],fill='#859394',width=2)
 for name,pts in sections_from_model(doc):
  fill=COL['native'] if 'source-ground' in name else COL['pile']
  d.polygon([tr(q)for q in pts],fill=fill,outline=COL['ink'],width=2)
  if 'source-ground' in name:
   extra=doc['unhandled_root_fields'];th=extra['backfill_thickness_m']
   if th>0:
    p0=tr([0,-.5+th]);p1=tr([1,-.5]);d.rectangle([p0,p1],fill=COL['fill'],outline=COL['ink'],width=2)
   top=pts[:,1].max();a,b=tr([0,top]),tr([1,top]);d.line([a,b],fill=COL['support'],width=5)
 d.line([tr([-0.1,0]),tr([3.35,0])],fill='#7f8f97',width=1)
 if labels:
  text(d,(x+12,y+1),'断面 Z=0.50 m',22,bold=True)
  text(d,(x+12,y+h-27),'点線=旧地表 / 緑=支持面',19,COL['muted'])
 return im

def validation(doc,material,state):
 issues=[];faces=set()
 for e in doc['elements']:
  for f in e['faces'].values():
   pts=tuple(sorted(tuple(round(z/16,8) for z in e['vertices'][v])for v in f['vertices']))
   if pts in faces:issues.append('duplicate_face')
   faces.add(pts)
 es={e['name']:e for e in doc['elements']}
 ground=volume(es[material['material_id']+'--source-ground'])
 expected=(1 if state['state_id']=='before' else .5)+state['backfill_volume_m3']
 pile=sum(volume(e)for e in doc['elements']if '--loose-pile' in e['name'])
 err=max(abs(ground-expected),abs(pile-state['loose_pile_volume_m3']))
 if err>1e-6:issues.append('volume')
 if sum(map(int,state['balances_mg'].values()))!=int(material['initial_dry_solids_mg']):issues.append('mass')
 return {'issues':issues,'source_plus_fill_model_volume_m3':ground,'pile_model_volume_m3':pile,'max_volume_error_m3':err,'duplicate_external_faces':len([x for x in issues if x=='duplicate_face']),'saved_geometry_sha256':hashlib.sha256(json.dumps(doc['elements'],sort_keys=True).encode()).hexdigest()}

def build():
 for n in bm.NAMES:bm.TILES.append(np.array(Image.open(bm.WORK/'minecraft-materials/tiles-256'/f'{n}.png').convert('RGBA')))
 (OUT/'models').mkdir(exist_ok=True);(OUT/'figures').mkdir(exist_ok=True)
 spec=importlib.util.spec_from_file_location('cycle_review',bm.OLD/'render-review.py');rr=importlib.util.module_from_spec(spec);spec.loader.exec_module(rr)
 rr.SCRATCH=bm.WORK/'cycle-render';rr.SCRATCH.mkdir(exist_ok=True,parents=True)
 review=rr.Review();allchecks=[];docs={}
 for m in DATA['materials']:
  mid=m['material_id'];row=[]
  for s in m['states']:
   bodies=[layered_ground(mid,s)]
   if s['loose_pile_volume_m3']>0:bodies.append(tri_prism(mid+'--loose-pile',1.25,2.25,0,1,0,s['loose_pile_triangular_prism_height_m'],bm.M[MAT[mid][1]]))
   bodies.append(container())
   name='cycle-'+mid+'-'+s['state_id'];extra={'source_ledger':'../material-cycle.json','source_ledger_sha256':sha(SRC),'material_id':mid,'state_id':s['state_id'],'label_ja':s['label_ja'],'dry_solids_mg':s['balances_mg'],'ground_top_y_m':s['surface_y_in_test_column_m'],'backfill_thickness_m':s['backfill_thickness_m'],'original_ground_extent_m':[[0,-1,0],[1,0,1]],'original_remaining_top_y_m':0 if s['state_id']=='before' else -.5,'loose_pile_volume_m3':s['loose_pile_volume_m3'],'backfill_volume_m3':s['backfill_volume_m3'],'unfilled_depth_m':s['unfilled_depth_m'],'view_revision':s['view_surface_revision'],'collision_revision':s['collision_revision'],'support_revision':s['support_revision'],'container_excluded_from_ledger':True,'specimen_type':'quantity accounting test column; not a naturally stable sand/gravel wall','status':s['status'],'camera':{'eye_m':EYE.tolist(),'target_m':TARGET.tolist(),'ortho_width_m':ORTHO,'light_direction':[-.31,.79,-.41]}}
   bm.export(name,bodies,origin=np.zeros(3),extra=extra)
   p=OUT/'models'/f'{name}.bbmodel';doc=json.loads(p.read_text());v=validation(doc,m,s)
   assert not v['issues'],(name,v)
   doc['unhandled_root_fields']['offline_geometry_check']=v
   p.write_text(json.dumps(doc,ensure_ascii=False,separators=(',',':'))+'\n')
   a=review.model(p);im,meta=review.image(a,EYE,TARGET,width=800,height=720,mode='textured',ortho=ORTHO)
   # Labels are external analytical annotation; all visible specimen geometry is loaded from p.
   draw=ImageDraw.Draw(im);text(draw,(22,18),m['label_ja']+' / '+s['label_ja'],31,bold=True)
   text(draw,(22,62),'保存BB原本の設計レンダー・実ゲーム未実施',22)
   text(draw,(22,678),'左：容器 / 中：残置 / 右：地盤',25)
   im.save(OUT/'figures'/f'{name}.png');row.append((s,doc,im));docs[(mid,s['state_id'])]=doc
   allchecks.append({'model':name,**v})
  assert row[3][1]['elements']==row[4][1]['elements']
  make_cycle_figure(m,row)
 make_material_sections(DATA['materials'],docs)
 print(json.dumps({'models':len(allchecks),'max_volume_error_m3':max(x['max_volume_error_m3']for x in allchecks),'duplicate_faces':sum(x['duplicate_external_faces']for x in allchecks),'mass_conservation':'20/20 exact integer mg','reentered_expected_geometry':'4/4 identical to backfilled; no actual save/load run','figure_source':'20 saved BBMODEL meshes; analytical cut Z=.5m','checks':allchecks},ensure_ascii=False,indent=2))

def make_cycle_figure(m,row):
 im=Image.new('RGB',(2500,1400),COL['back']);d=ImageDraw.Draw(im)
 text(d,(40,20),m['label_ja']+'｜掘る・回収・埋め戻す・再入場',48,bold=True)
 text(d,(42,92),'設計比較：同じカメラ・光・縮尺。容器の大きさは量を表さない。試験柱の元の体積は1.000 m³。',29)
 dens=m['density_kg_per_m3'];text(d,(42,135),f"密度は数量例の提案値：原地盤 {dens['original_ground']} / ほぐれ {dens['loose']} / 埋戻 {dens['backfill']} kg/m³。実測・採用値ではない。",27,COL['muted'])
 for i,(s,doc,shot) in enumerate(row):
  x=28+i*495
  d.rounded_rectangle((x,195,x+477,1350),radius=12,fill='white',outline=COL['border'],width=2)
  title=s['label_ja'].replace('の期待状態','（期待）');text(d,(x+17,214),f'{i+1}. {title}',32,bold=True)
  # Source render is resized uniformly. Remove already-labeled top margin only in layout by re-rendering from model.
  thumb=shot.resize((462,416),Image.Resampling.LANCZOS);im.paste(thumb,(x+8,268))
  yy=715;b=s['balances_kg']
  for k,l in [('original_ground','原地盤'),('loose_in_world','残置'),('inventory','所持'),('backfilled_ground','埋戻')]:
   text(d,(x+21,yy),l,30);text(d,(x+230,yy),kg(b[k])+' kg',30,bold=True);yy+=48
  text(d,(x+21,yy+3),'合計 '+kg(sum(b.values()))+' kg',30,bold=True);yy+=52
  text(d,(x+21,yy),f"残置 {s['loose_pile_volume_m3']:.4f} m³",25);yy+=38
  text(d,(x+21,yy),f"戻し厚 {s['backfill_thickness_m']:.4f} m",25);yy+=38
  text(d,(x+21,yy),f"未充填 {s['unfilled_depth_m']:.4f} m",25);yy+=35
  draw_section(im,doc,(x+15,1130,447,200))
 text(d,(40,1360),'見た目・衝突・支持の版を一組で更新。再入場は保存後に同じ状態へ復帰すべき設計図で、実復帰の証拠ではない。',27,COL['muted'])
 im.save(OUT/'figures'/('cycle-'+m['material_id']+'.png'))

def make_material_sections(materials,docs):
 im=Image.new('RGB',(2500,1600),COL['back']);d=ImageDraw.Draw(im)
 text(d,(45,22),'4材の断面と、砂礫の側崩れで追加移動する量',47,bold=True)
 text(d,(45,91),'上段：保存BB原本をZ=0.50 mで切断。下段：自然な側壁の崩れを数量移動として表す別の模式図。',29)
 for i,m in enumerate(materials):
  x=30+i*617;mid=m['material_id'];doc=docs[(mid,'backfilled')]
  d.rounded_rectangle((x,153,x+593,800),radius=10,fill='white',outline=COL['border'],width=2)
  text(d,(x+22,173),m['label_ja']+' / 埋め戻し後',35,bold=True)
  draw_section(im,doc,(x+16,245,560,280))
  text(d,(x+22,535),f"戻し厚 {doc['unhandled_root_fields']['backfill_thickness_m']:.4f} m",29,bold=True)
  lines=wrap(m['cut_face_design'],18)+wrap(m['support_design'],18)
  for j,l in enumerate(lines):text(d,(x+22,590+j*33),l,25)
 text(d,(44,830),'砂・礫の無拘束な側壁を、垂直のまま永久に残すという仕様ではない。',34,bold=True)
 # Quantitative illustrative collapse cross-section, one metre extrusion. Same densities as ledger.
 for i,mid in enumerate(['sand','gravel']):
  m=next(x for x in materials if x['material_id']==mid);x0=35+i*1240
  d.rounded_rectangle((x0,900,x0+1210,1540),radius=10,fill='white',outline=COL['border'],width=2)
  text(d,(x0+25,920),m['label_ja']+'：追加の原地盤 0.125 m³ が崩れた例',32,bold=True)
  sx=380;sy=220;ox=x0+430;oy=1040
  def tr(x,y):return(ox+x*sx,oy-y*sy)
  # Surrounding native side cut, and lower hole floor.
  native=[[-1,-.7],[-1,0],[-.5,0],[0,-.5],[1.15,-.5],[1.15,-.7]]
  d.polygon([tr(*p)for p in native],fill='#c0ad84',outline=COL['ink'],width=3)
  # Eroded triangle ghost: original side x-.5..0, y-.5..0.
  ghost=[[-.5,0],[0,0],[0,-.5]]
  pts=[tr(*p)for p in ghost];d.line(pts+[pts[0]],fill='#b25942',width=3)
  for j in range(1,7):
   z=j/7;d.line([tr(-.5+.5*z,0),tr(-.5+.5*z,-.5*z)],fill='#b25942',width=2)
  mass=.125*m['density_kg_per_m3']['original_ground'];v=mass/m['density_kg_per_m3']['loose'];h=2*v
  pile=[[0,-.5],[0,-.5+h],[1,-.5]];d.polygon([tr(*p)for p in pile],fill='#e2c882',outline='#826b36',width=3)
  # Explicit transfer arrow above specimen.
  d.line([tr(-.15,.12),tr(.60,.12)],fill='#396a83',width=5);end=tr(.6,.12);d.polygon([end,(end[0]-17,end[1]-10),(end[0]-17,end[1]+10)],fill='#396a83')
  text(d,(x0+28,1240),f"原地盤 -{mass:g} kg → 周囲の残置 +{mass:g} kg",31,bold=True)
  text(d,(x0+28,1293),f"追加の残置体積 {v:.6f} m³。回収分にはまだ入れない。",28)
  text(d,(x0+28,1340),'穴・裾・衝突・支持の全変更を同じ取引で保存する。',28)
  text(d,(x0+28,1387),'例の奥行1m。模式図の角度・形は自然安定角の採用値ではない。',25,COL['muted'])
  text(d,(x0+28,1434),'崩れ量・粒度・締固め・滑り/支持は05・20・21の確認待ち。',25,COL['muted'])
 text(d,(45,1560),'乾いた土は土塊と層、砂は連続面、礫は塊と空隙、岩は母岩と砕石の区別を保つ。戻すだけで母岩・表土・根は再生しない。',26,COL['muted'])
 im.save(OUT/'figures/material-sections.png')

if __name__=='__main__':build()
