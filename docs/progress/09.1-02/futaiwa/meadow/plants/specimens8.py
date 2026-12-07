"""Scaled views of actual regenerated specimens. Selection inspects conditions, never edits the scene."""
from PIL import Image,ImageDraw,ImageFont
import numpy as np,json
from habitat8 import D,W,surface
from plants8 import apply_atlas
from pathlib import Path
FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
BOLD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def ft(size,b=False):return ImageFont.truetype(BOLD if b else FONT,size,index=0)
def text(dr,xy,value,size,fill='#263b32',bold=False):dr.text(xy,value,font=ft(size,bold),fill=fill,stroke_width=0)
def choose(q,mask,target):
 ids=np.flatnonzero(mask);return ids[np.argmin(np.linalg.norm(q[ids,:2]-target,axis=1))]
def plant_scene(v,p,c,atlas):
 # Orthographic, same scale, daylight, and camera elevation in all panels.
 factor=2;w,h=367*factor,312*factor;sc=195*factor
 pos=v[:,:,:3].copy();x,z=p[:2];ground=float(surface(c,np.array([x]),np.array([z]))[0]);origin=np.array([x,ground,z])
 # Small cross section of the actual support: archived triangle heights clipped to this plot.
 surf=[];mat=[];n=8
 xs=np.linspace(x-.33,x+.33,n);zs=np.linspace(z-.21,z+.21,n)
 for i in range(n-1):
  for j in range(n-1):
   xx=xs[[i,i+1,i,i+1]];zz=zs[[j,j,j+1,j+1]];p4=np.column_stack([xx,surface(c,xx,zz),zz])
   for ix in [[0,1,3],[0,3,2]]:surf.append(p4[ix]);mat.append(0)
 for j in [0,n-1]:
  for i in range(n-1):
   xx=xs[[i,i+1]];zz=np.array([zs[j]]*2);p2=np.column_stack([xx,surface(c,xx,zz),zz]);bottom=p2.copy();bottom[:,1]-=.06
   surf.extend([[p2[0],p2[1],bottom[1]],[p2[0],bottom[1],bottom[0]]]);mat.extend([1,1])
 for i in [0,n-1]:
  for j in range(n-1):
   xx=np.array([xs[i]]*2);zz=zs[[j,j+1]];p2=np.column_stack([xx,surface(c,xx,zz),zz]);bottom=p2.copy();bottom[:,1]-=.06
   surf.extend([[p2[0],p2[1],bottom[1]],[p2[0],bottom[1],bottom[0]]]);mat.extend([1,1])
 shape=np.concatenate([pos,np.array(surf)])-origin;uv=np.concatenate([v[:,:,6:8],np.zeros((len(surf),3,2))]);ids=np.r_[v[:,0,8],mat].astype(int)
 at=np.radians(23);pitch=np.radians(12);right=np.array([np.cos(at),0,-np.sin(at)]);fore=np.array([np.sin(at),0,np.cos(at)])
 screen_y=np.array([0.,np.cos(pitch),0])-fore*np.sin(pitch);toward=fore*np.cos(pitch)+np.array([0,np.sin(pitch),0])
 xx=w/2+sc*(shape@right);yy=261*factor-sc*(shape@screen_y);zz=shape@toward
 img=np.empty((h,w,3),'u1');img[:]=[242,243,233];depth=np.full((h,w),-1e5)
 light=np.array([-.47,.82,.32])
 for t in range(len(shape)):
  tx=xx[t];ty=yy[t];tz=zz[t]
  a=max(0,int(np.floor(tx.min())));b=min(w,int(np.ceil(tx.max()+1)));d=max(0,int(np.floor(ty.min())));e=min(h,int(np.ceil(ty.max()+1)))
  if b<=a or e<=d:continue
  yb,xb=np.mgrid[d:e,a:b];xb=xb+.5;yb=yb+.5
  den=(ty[1]-ty[2])*(tx[0]-tx[2])+(tx[2]-tx[1])*(ty[0]-ty[2])
  if abs(den)<1e-8:continue
  ka=((ty[1]-ty[2])*(xb-tx[2])+(tx[2]-tx[1])*(yb-ty[2]))/den
  kb=((ty[2]-ty[0])*(xb-tx[2])+(tx[0]-tx[2])*(yb-ty[2]))/den
  kc=1-ka-kb;zval=ka*tz[0]+kb*tz[1]+kc*tz[2];valid=(ka>=0)&(kb>=0)&(kc>=0)&(zval>depth[d:e,a:b])
  if not valid.any():continue
  depth[d:e,a:b][valid]=zval[valid]
  if ids[t]<2:color=np.array([155,137,102]) if ids[t]==0 else np.array([121,104,82])
  else:
   nrm=np.cross(shape[t,1]-shape[t,0],shape[t,2]-shape[t,0]);nrm/=max(np.linalg.norm(nrm),1e-10)
   tex=(ka[valid,None]*uv[t,0]+kb[valid,None]*uv[t,1]+kc[valid,None]*uv[t,2])*64
   idx=np.floor(tex).astype(int)%64
   color=atlas[ids[t],idx[:,1],idx[:,0],:3]* (.78+.25*abs(nrm@light))
  img[d:e,a:b][valid]=np.uint8(np.clip(color,0,255))
 return Image.fromarray(img).resize((w//factor,h//factor),Image.Resampling.LANCZOS),float((pos[:,:,1]-ground).max())
def run(out=D/'generated',work=W):
 rec=np.load(out/'plants.npz');g=rec['grass'];b=rec['flowers'];c=np.load(work/'palette/clean-run/wash-prepared/earth/basin.npz')['corners']
 at=apply_atlas(np.zeros((1,64,64,4),'u1'))
 # Every specimen is chosen by class and nearest station; selected IDs and coordinates are saved.
 target=[20.5,65.5];g0=g[:,13]==0
 gs=[choose(g,g0&(g[:,9]>.68)&(g[:,14]<=2)&(g[:,15]==0),target),
     choose(g,g0&(g[:,3]<.4)&(g[:,5]>=.5)&(g[:,10]<.55)&(g[:,15]==0),target),
     choose(g,g0&(g[:,3]<.4)&(g[:,5]>=.5)&(g[:,10]>.76)&(g[:,15]==1),target),
     choose(g,g0&(g[:,3]>=.78)&(g[:,3]<=.99)&(g[:,15]==0)&(g[:,16]>.65),target)]
 source=[42.,80.];white=b[:,5]==0
 fs=[choose(b,white&(b[:,12]==0),source),choose(b,white&(b[:,12]==1),source),choose(b,white&(b[:,12]==2)&(b[:,13]==0),source),choose(b,white&(b[:,12]==2)&(b[:,13]>0),source)]
 board=Image.new('RGB',(1620,1128),'#f8f7ef');dr=ImageDraw.Draw(board)
 text(dr,(45,26),'双岩沢　｜　現地から取り出した同種の株',42,bold=True)
 text(dr,(47,91),'形態の比較用。各列の縮尺・光・向きは共通。下の土片はその株が乗る原本地表の断面。',22)
 text(dr,(46,147),'束草　／　二列の節葉と小穂を共有する四つの株',26,bold=True)
 text(dr,(46,616),'輪花　／　同じ散布群に混在する葉株・つぼみ・低い花・高い花',26,bold=True)
 out_rows=[]
 for family,table,titles,items,y in [('grass',g,['踏まれる道肩','群れの内側・若株','群れの内側・有穂株','群れの外縁'],gs,192),('flowers',b,['花のない葉株','閉じたつぼみ','草間の低い花','草上に出る花茎'],fs,661)]:
  tris=np.load(out/(family+'.npy'),mmap_mode='r').reshape(-1,3,15);owners=np.load(out/(family+'-owners.npy'))
  for j,(title,who) in enumerate(zip(titles,items)):
   x=46+j*393;row=table[who];pic,height=plant_scene(tris[owners==who],row,c,at)
   board.paste(pic,(x,y));dr.rectangle((x,y,x+366,y+311),outline='#c5cbb8',width=1)
   dr.line((x+17,y+289,x+56,y+289),fill='#38483b',width=2)
   for xe in [17,56]:dr.line((x+xe,y+285,x+xe,y+293),fill='#38483b',width=2)
   text(dr,(x+64,y+274),'20 cm',14)
   text(dr,(x+2,y+320),title,25,bold=True)
   detail=(f'分げつ {int(row[14])} 本  ·  踏圧 {row[9]:.2f}' if family=='grass' else f'母群 {int(row[2]):02d}  ·  花の適性 {row[15]:.2f}')
   text(dr,(x+2,y+365),f'実高 {height:.2f} m　｜　{detail}',18)
   text(dr,(x+2,y+399),f'株 {who:04d}　X {row[0]:.2f}   Z {row[1]:.2f}',16,fill='#586454')
   out_rows.append({'family':family,'id':int(who),'case':title,'x':row[0],'z':row[1],'visible_height_m':height,'nucleus':int(row[2])})
 board.save(out/'specimens.jpg',quality=94,subsampling=0)
 (out/'specimens.json').write_text(json.dumps(out_rows,ensure_ascii=False,indent=2))
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=D/'generated');p.add_argument('--work',type=Path,default=W)
 a=p.parse_args();run(a.out,a.work)
