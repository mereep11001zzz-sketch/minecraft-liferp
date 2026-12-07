"""Futaiwa review: grass and litter pigment, without moving any ground or tree vertex."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter
D=Path(__file__).resolve().parent
RGB=[(111,137,67),(120,143,75),(134,149,77),(151,112,58),(133,103,67),(119,102,68),(102,79,53)]
AMPS=[11,12,10,12,10,8,9]
def apply_atlas(atlas):
 out=np.zeros((max(204,len(atlas)),64,64,4),'u1');out[:len(atlas)]=atlas
 for j,c in enumerate(RGB):
  rng=np.random.default_rng(1118+j)
  n=gaussian_filter(rng.normal(size=(64,64)),(.95,2.2) if j>=3 else (2.5,.92),mode='wrap')
  n/=n.std();q=np.digitize(n,[-1.4,-.42,.85,1.55])-2
  out[185+j,:,:,:3]=np.clip(np.array(c)+AMPS[j]*q[...,None],0,255);out[185+j,:,:,3]=255
 f=np.load(D/'generated/fields.npz')['tiles']
 for j in range(4):out[192+j]=f[j]
 cover=np.load(D/'generated/fields.npz')['cover']
 out[196:204]=cover
 return out

def apply_depth(src):return src

def apply_fragment(src):
 hook='out vec4 col;'
 if src.count(hook)!=1:raise ValueError('Missing ground colour output')
 src=src.replace(hook,'''
vec4 fd7(ivec2 p){p=clamp(p,ivec2(0),ivec2(111,127));return texelFetch(atlas,ivec3(p%64,192+p.x/64+(p.y/64)*2),0);}
float edge7(vec2 point){
 ivec2 n=ivec2(floor(point*4.));int b=int(round(texelFetch(atlas,ivec3(n.x/8,n.y%64,196+n.y/64),0)[(n.x%8)/2]*255.));
 return float((b>>(4*(n.x%2)))&15)/15.;
}
uint hs7(ivec2 p,uint seed){uint a=uint(p.x)*2246822519u+uint(p.y)*3266489917u+seed*1597334677u;a=(a^(a>>15u))*2246822519u;return a^(a>>13u);}
float rv7(ivec2 p,uint s){return float(hs7(p,s))/4294967296.;}
'''+hook)
 hook='float lit=dot(n,sunDir);'
 if src.count(hook)!=1:raise ValueError('Missing archived daylight hook')
 return src.replace(hook,'''
 int layerForest7=0;
 // Thin, settled leaf fragments are drawn on the existing top face in native world pixels.
 // Cubic root-protection is handled conservatively by the cell flag before the interpolated supply.
 if(pos.x>0. && pos.x<112. && pos.z>0. && pos.z<128. && physicalNormal.y>.62 &&
    (mat==1 || mat==3 || mat==6 || mat==7) && edgeClass6!=2 && edgeClass6!=5 && edgeReason6!=1 && edgeReason6!=3 && edgeReason6!=4){
   ivec2 cell=ivec2(floor(pos.xz));vec4 f=fd7(cell);
   if(f.a>.99){
    vec2 g=pos.xz-.5;ivec2 i=ivec2(floor(g));vec2 u=fract(g);
    vec2 mixfield=mix(mix(fd7(i).rg,fd7(i+ivec2(1,0)).rg,u.x),mix(fd7(i+ivec2(0,1)).rg,fd7(i+ivec2(1,1)).rg,u.x),u.y);
    ivec2 pix=ivec2(floor(pos.xz*16.));
    float rich=max(mixfield.x,mixfield.y)*edge7(pos.xz);
    if(rich>.03){
     // The fine material fills hollows first; superposed coherent flecks come from offset 8px cells.
     float grain7=rv7(pix/2,352u);bool broad=mixfield.x>=mixfield.y;
     layerForest7=broad?1:2;
     vec3 fines=broad?vec3(.369,.290,.188):vec3(.335,.286,.207);
     surface.rgb=mix(surface.rgb,fines,rich*(.53+.14*grain7));
     for(int k=0;k<2;k++){
       ivec2 o=k==0?ivec2(0):ivec2(4,3),p=(pix+o)/8;vec2 xy=vec2((pix+o)%8)+.5;
       float chance=rv7(p,uint(77+k*31)),j=rv7(p,uint(15+k*21)),h=rv7(p,uint(66+k*17));
       vec2 v=xy-(vec2(2.)+vec2(h,j)*4.);
       if((hs7(p,uint(8+k))&1u)>0u)v=v.yx;
       if((hs7(p,uint(32+k))&1u)>0u)v.y*=-1.;
       bool mark=broad?(abs(v.x)+abs(v.y)*1.40<2.1+1.4*j && abs(v.x)<2.7):(abs(v.y-v.x*(h-.48))<.58 && abs(v.x)<2.55);
       if(mark && chance<rich*.98){
        vec3 fleck=broad?mix(vec3(.41,.32,.215),vec3(.66,.515,.313),j):mix(vec3(.40,.335,.235),vec3(.57,.48,.31),j);
        surface.rgb=mix(surface.rgb,fleck,.72+.17*h);
       }
     }
    }
   }
 }
 '''+hook)
