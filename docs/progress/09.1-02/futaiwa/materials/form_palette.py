import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageDraw

def stripe(im,xy,fill,width=1):
 d=ImageDraw.Draw(im)
 for i in (-64,0,64):
  for j in (-64,0,64):d.line([(x+i,y+j) for x,y in xy],fill=fill,width=width)

def bark(kind):
 rng=np.random.default_rng(91+kind)
 palettes=[['#625846','#766a53','#83765d','#93836a'],['#665441','#7b654c','#89735a','#998165'],['#666356','#737364','#828273','#8f8d79']]
 shape=[(6,1.8),(3.8,2.65),(3.2,2.3)][kind]
 n=gaussian_filter(rng.normal(size=(64,64)),shape,mode='wrap');n=(n-n.mean())/n.std()
 pal=np.array([(*bytes.fromhex(x[1:]),255) for x in palettes[kind]],'u1')
 im=Image.fromarray(pal[np.digitize(n,[-1.13,.20,1.68])]);d=ImageDraw.Draw(im)
 for k in range([43,59,63][kind]):
  x,y=map(int,rng.integers(64,size=2));L=int(rng.integers(3,11));v=pal[0 if k%4 else 3]
  if kind==0:pts=[(x,y),(x,y+L//2),(x+1,y+L//2+1),(x+1,y+L)]
  elif kind==1:pts=[(x-2,y),(x,y-1),(x+2,y+1),(x+2,y+int(rng.integers(2,5)))]
  else:pts=[(x,y),(x+int(rng.integers(2,5)),y)]
  stripe(im,pts,tuple(v))
 return np.asarray(im)

def leaf_col(k):
 return [[(60,80,50),(75,98,57),(90,111,64),(108,126,72)],[(51,74,55),(64,88,62),(77,99,68),(91,111,75)],[(61,82,51),(74,100,57),(89,115,65),(104,126,71)]][k]

def leaf_core(k):
 rng=np.random.default_rng(481+k)
 pat=gaussian_filter(rng.normal(size=(64,64)),(1.0,2.6) if k==1 else (1.7,1.9),mode='wrap');pat=(pat-pat.mean())/pat.std()
 a=gaussian_filter(rng.normal(size=(64,64)),(1.8,2.3),mode='wrap');a=(a-a.mean())/a.std()
 pal=np.array(leaf_col(k),'u1');out=np.zeros((64,64,4),'u1');out[:,:,:3]=pal[np.digitize(pat,[-.8,.10,1.52])];out[:,:,3]=np.where(a<[-1.16,-.93,-1.01][k],0,255)
 return out

def twig(k):
 # Axis UV v=0 is the attachment. For wider sprays the 1m motif repeats at native pixel density.
 im=Image.new('RGBA',(16,16),(0,0,0,0));d=ImageDraw.Draw(im);p=leaf_col(k)
 d.line([(8,0),(8,5),(7,10),(8,15)],fill=tuple(p[0])+ (255,))
 for j in range(3):
  y=2+j*4
  for side in [-1,1]:
   s=y+(side==1);w=5 if j<2 else 3
   if k==1:
    for u in range(3): d.line((8,s-1+u,8+side*(w-u//2),s+3+u),fill=p[1+(j+u)%3])
   elif k==0:
    poly=[(8,s),(8+side*2,s),(8+side*3,s+1),(8+side*w,s+1),(8+side*(w+1),s+3),(8+side*(w-1),s+4),(8+side*2,s+3)]
    d.polygon(poly,fill=p[1+j%2]);d.line((8+side*3,s+1,8+side*w,s+2),fill=p[3])
   else:
    d.polygon([(8,s),(8+side*3,s-1),(8+side*w,s),(8+side*(w+1),s+2),(8+side*3,s+3)],fill=p[1+j%2]);d.line((8+side*2,s,8+side*4,s+1),fill=p[2])
 return np.tile(np.array(im),(4,4,1))

def tiled(cols,k):
 rng=np.random.default_rng(33+k);f=gaussian_filter(rng.normal(size=(64,64)),(1.3,1.1),mode='wrap');f=(f-f.mean())/f.std();p=np.array([(*bytes.fromhex(c),255) for c in cols],'u1')
 return p[np.digitize(f,[-.89,.79])]

def frond_tile():
 # 16 px², base at (8,0); paired lobes stay connected to the rachis.
 im=Image.new('RGBA',(16,16),(0,0,0,0));d=ImageDraw.Draw(im);d.line((8,0,8,15),fill='#839255')
 for i,w in ((3,3),(5,5),(8,6),(11,4),(13,2)):
  for side in (-1,1):
   d.polygon([(8,i),(8+side*w,i-2),(8+side*(w-1),i+1),(8+side*2,i+2)],fill=('#506f42' if (i+side)%3 else '#799157'))
 return np.tile(np.asarray(im),(4,4,1))

def apply_atlas(base):
 out=np.zeros((max(len(base),58),64,64,4),'u1');out[:len(base)]=base
 for i in range(3):out[8+i]=bark(i);out[11+i]=leaf_core(i);out[23+i]=twig(i)
 pals={40:('64783f','82944e','9eaa61'),41:('456947','627e4d','80915a'),42:('536d45','6e8756','8d9c64'),43:('586d45','76874e','8d9b58'),44:('b99953','dec16a','ecd485'),45:('abafa0','d5d7b6','edebce'),46:('997e5c','baa484','cfc2a2'),47:('8a5740','ae734c','c28c5e'),48:('8b6d4e','a98860','bba07b'),49:('967c5e','bfa27a','cbb38c'),50:('586e40','70864b','869450'),51:('4c6846','617c4c','80915c')}
 for m,cols in pals.items():out[m]=tiled(cols,m)
 out[52]=frond_tile();return out
