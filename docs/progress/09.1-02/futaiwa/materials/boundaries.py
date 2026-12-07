"""Offline review only: world-fixed 16 px/m material masks. Never uploads vertices."""
from pathlib import Path
import numpy as np

H=128*16
W=112*16
BASE=64
NAMES=('unchanged','tread','shoulder-earth','shoulder-short-grass','shoulder-turf',
       'slope-short-grass','slope-earth','slope-stone','slope-turf',
       'fissure-earth','fissure-short-grass','root-earth','root-litter',
       'canopy-litter','canopy-earth','unused')
MATERIAL=np.asarray([0,2,3,7,1,7,3,5,1,3,7,3,53,53,3,0],'u1')

def pack(code):
    """Eight 4-bit surface samples per RGBA8 texel, 4 X by 2 Z."""
    if code.shape != (H,W) or code.max()>15:
        raise ValueError('Expected a 112 × 128 m native-pixel classification map')
    blocks=code.reshape(H//2,2,W//4,4).transpose(0,2,1,3).reshape(H//2,W//4,8)
    return blocks[:,:,0::2] | (blocks[:,:,1::2]<<4)

def add_fields(atlas,field_path=None):
    if len(atlas)>BASE:
        raise ValueError('Reserved boundary field overlaps existing atlas layers')
    target=Path(field_path or Path(__file__).with_name('edge-fields.npz'))
    with np.load(target) as data:
        packed=pack(data['code'])
    layers=packed.reshape(16,64,7,64,4).transpose(0,2,1,3,4).reshape(112,64,64,4)
    out=np.zeros((BASE+len(layers),64,64,4),'u1')
    out[:len(atlas)]=atlas
    out[BASE:]=layers
    return out

def tag_source(source):
    if 'int edgeClass6=' in source:
        return source
    marker='vec3 n=normalize(norm);bool soilInStone=false;'
    if source.count(marker)!=1:
        raise ValueError('Requires the archived physical-normal rock stage')
    source=source.replace(marker,marker+'int edgeClass6=mat; int edgeReason6=0;')
    marker='surface=texture(atlas,vec3(uv,float(typ)));'
    if source.count(marker)!=2: raise ValueError('Requires two archived substrate selections')
    return source.replace(marker,'edgeClass6=typ;'+marker)

def apply_fragment(source):
    source=tag_source(source)
    marker='out vec4 col;'
    glsl=r"""
int edgeRole6(vec2 p){
    ivec2 px=ivec2(floor(p*16.));
    ivec2 q=px/ivec2(4,2);
    vec4 bytes=texelFetch(atlas,ivec3(q%64,64+q.x/64+7*(q.y/64)),0);
    int ch=(px.y%2)*2+(px.x%4)/2;
    int b=int(round(bytes[ch]*255.0));
    return (b>>(4*(px.x%2)))&15;
}
"""
    if source.count(marker)!=1: raise ValueError('Missing fragment output')
    source=source.replace(marker,glsl+marker)
    marker=' if(pos.x>=0. && pos.x<112. && pos.z>=0. && pos.z<128. && (mat==5 || mat==1 || mat==7 || mat==6 || mat==3)){'
    if source.count(marker)!=1: raise ValueError('Requires the archived moss and forest-floor stage')
    paint='if(mat==5 && !soilInStone && emerged){'
    if source.count(paint)!=1: raise ValueError('Missing archived rock painter')
    source=source.replace(paint,'if(mat==5 && !soilInStone && emerged && (edgeReason6==0 || edgeClass6==5)){')
    return source.replace(marker,r"""
 if(pos.x>=0. && pos.x<112. && pos.z>=0. && pos.z<128. && physicalNormal.y>.46 &&
    (mat==1 || mat==2 || mat==3 || mat==5 || mat==7)){
    int r=edgeRole6(pos.xz);
    if(r>0 && r<15){
      int typ=r==1?2:((r==3 || r==5 || r==10)?7:((r==4 || r==8)?1:(r==7?5:((r==12 || r==13)?53:3))));
      edgeClass6=typ; edgeReason6=r<=4?1:(r<=8?2:(r<=10?3:(r<=12?4:5)));
      // Preserve the archived normals/shadows and cutout alpha. Bedrock sediment
      // follows the physical tile projection; rock itself keeps its original UV.
      vec2 tileUV=(mat==5 && typ!=5)?physicalUV:uv;
      vec3 selected=texture(atlas,vec3(tileUV,float(typ))).rgb;
      // Keep the existing root-side ground visible through a sparse scatter of
      // settled earth/duff; the old solid root silhouette takes precedence.
      float pigment=(r==11?.50:(r==12?.42:(r==13?.50:1.)));
      surface.rgb=mix(surface.rgb,selected,pigment);
    }
 }
 """+marker)
