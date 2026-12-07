"""RGB material changes for the Futaiwa border study. The C atlas is the immutable base."""
from pathlib import Path
import json, hashlib
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image,ImageDraw

HERE=Path(__file__).resolve().parent
LUMA=np.array([.2126,.7152,.0722])
# Add these to each RGB texel. No pixels, contrasts, UVs or patterns move under a region change.
REGIONS={'futaiwa':(0,0,0),'cool':(-7,1,8),'warm':(7,-1,-8)}
SPECIES_TILES={'wind_oak':(8,11,23),'ridge_pine':(9,12,24),'water_alder':(10,13,25)}
N=64
OAK_COL=np.array([(82,73,58),(101,90,72),(116,103,82),(128,115,92),(139,125,102)])
DUFF_COL=np.array([(63,56,45),(79,69,55),(99,86,68),(114,98,75),(127,108,82)])

def add_rgb(rgb,offset):
    out=rgb.astype('int16')+np.asarray(offset,dtype='int16')
    if out.min()<0 or out.max()>255:raise ValueError('Colour adjustment would clip the pattern. Choose a smaller regional offset.')
    return out.astype('uint8')

def rgb_native(name, block_textures):
    src=Path(block_textures)/(name+'.png')
    a=np.asarray(Image.open(src).convert('RGBA'))
    if a.shape!=(16,16,4):raise ValueError(f'Expected native 16px texture: {src}')
    manifest=json.loads((HERE/'pigment-inputs.json').read_text())
    if hashlib.sha256(a.tobytes()).hexdigest()!=manifest[name]['rgba_sha256']:raise ValueError('Unexpected source pixels: '+name)
    return a[:,:,:3]

def tiled_native(name,directory,offset):
    return np.tile(add_rgb(rgb_native(name,directory),offset),(4,4,1))

def stroke(draw,pts,fill,width=1):
    for u in (-N,0,N):
        for v in (-N,0,N):
            draw.line([(x+u,y+v) for x,y in pts], fill=tuple(map(int,fill)),width=width)

def bark(rotted=False):
    """4 m periodic motif built from discontinuous longitudinal plates and splitting seams."""
    rng=np.random.default_rng(31607 if rotted else 59283)
    p=DUFF_COL if rotted else OAK_COL
    wav=gaussian_filter(rng.normal(size=(N,N)),(5.3,2.2),mode='wrap')
    q=(wav-wav.mean())/wav.std()
    im=Image.fromarray(np.asarray(p[np.digitize(q,[-1.7,-.62,.58,1.96])],'uint8'))
    dr=ImageDraw.Draw(im)
    for i in range(32 if rotted else 26):
        x,y=(int(a) for a in rng.integers(0,N,size=2));length=int(rng.integers(5,15 if rotted else 12));side=rng.choice([-1,1]);wig=int(side*(1+(i%4==0)));s=int(length*.4);t=int(length*.70)
        path=[(x,y),(x,y+s),(x+wig,y+s+1),(x+wig,y+t),(x,y+t+1),(x,y+length)]
        stroke(dr,path,p[0 if i%4 else 1],2 if rotted and i%5==0 else 1)
        if i%3==0:
            stroke(dr,[(x+wig,y+s+1),(x+wig+side*2,y+s+3),(x+wig+side*2,y+s+6)],p[1],1)
        if not rotted and i%3==1:
            stroke(dr,[(x+1,y+1),(x+1,y+s)],p[3],1)
        if rotted:
            stroke(dr,[(x-1,y+t+2),(x+2,y+t+3),(x+3,y+t+4)],p[1])
            if i%5==0:
                stroke(dr,[(x+1,y+s+1),(x+2,y+s+2),(x+2,y+length-1)],p[4],1)
    return np.asarray(im)

def leaf_rgb(c,mid):
    """Keep the accepted alpha and visible leaf footprint; give the opaque pigment a species-specific grain."""
    species=(mid-11)%3; outer=mid>=23; rng=np.random.default_rng(8602+species+int(outer)*37)
    # Field is broad for leaf blades, anisotropic for needles and finer for riparian leaves.
    sigma=[(1.85,2.15),(2.85,.82),(1.1,1.55)][species]
    v=gaussian_filter(rng.normal(size=(N,N)),sigma,mode='wrap');v=(v-v.mean())/v.std()
    im=Image.fromarray(np.asarray(np.clip(128+np.digitize(v,[-1.15,-.28,.89])*6-8,0,255),np.uint8))
    d=ImageDraw.Draw(im)
    for _ in range([128,185,120][species]):
        x,y=map(int,rng.integers(N,size=2));a=int(rng.choice([-1,1]));tone=int(rng.choice([107,117,139,146]))
        for dx in [-N,0,N]:
            for dy in [-N,0,N]:
                xx=x+dx;yy=y+dy
                if species==0:
                    d.polygon([(xx,yy),(xx+a*2,yy),(xx+a*3,yy+1),(xx+a,yy+2),(xx,yy+1)], fill=tone)
                elif species==1:
                    d.line([(xx,yy),(xx+a*2,yy+2),(xx+a*2,yy+3)],fill=tone)
                    d.point((xx+a,yy+2),fill=tone)
                else:
                    d.rectangle((xx,yy,xx+1,yy+1), fill=tone)
                    if tone>128:d.point((xx+2,yy+1),fill=139)
    pigment=(np.asarray(im).astype(float)-128.)[:,:,None]
    existing=c[:,:,:3].astype(float)
    return np.uint8(np.clip(np.round(existing*.55+np.array([(80,102,61),(65,89,65),(78,104,69)])[species]*.45+pigment*.74),0,255))

def apply_atlas(before,block_textures,region=None,species_offsets=None):
    if before.shape[0]<55 or before.shape[1:]!=(64,64,4):raise ValueError('Need accepted 4 m C atlas')
    region='futaiwa' if region is None else region
    offset=np.asarray(REGIONS[region],dtype='int16')
    out=before.copy()
    out[8,:,:,:3]=add_rgb(bark(False),offset)  # newly painted broadleaf plates
    # Original spruce's small light/dark steps already fit. Use a constant RGB shift, exactly preserving every difference.
    out[9,:,:,:3]=tiled_native('spruce_log',block_textures,np.array([49,54,55])+offset)
    out[10,:,:,:3]=add_rgb(before[10,:,:,:3],offset)  # riparian's custom transverse marks remain
    for mid in (11,12,13,23,24,25):out[mid,:,:,:3]=add_rgb(leaf_rgb(before[mid],mid),offset)
    for species, pigment in (species_offsets or {}).items():
        ids=list(SPECIES_TILES[species])
        if len(pigment)!=3 or any(int(value)!=value for value in pigment):
            raise ValueError('Species pigment requires three integer channels')
        out[ids,:,:,:3]=add_rgb(out[ids,:,:,:3],pigment)
    # Litter pigment respects the old mask and terrain6's soil/decay designations.
    out[53,:,:,:3]=tiled_native('podzol_top',block_textures,(31,26,31))
    out[54,:,:,:3]=bark(True)  # alpha remains exactly as C: reserved RGB-only tile
    assert np.array_equal(out[:len(before),:,:,3],before[:,:,:,3])
    return out

def tag_logs(wood_array,record_path):
    obj=json.loads(Path(record_path).read_text())['objects']
    v=wood_array.copy()
    for row in obj.values():
        if row['kind']!='log':continue
        lo,hi=row['new'];part=v[lo:hi];mask=np.isin(part[:,8],[8,9,10])
        if not np.all(part[mask,14]==0):raise ValueError('Unexpected occupied aux tag')
        part[mask,14]=-(1.+float(row['decay']))
    return v

def apply_fragment(glsl):
    hook='float lit=dot(n,sunDir);'
    if glsl.count(hook)!=1:raise ValueError('Missing daylight hook')
    return glsl.replace(hook, '''
 if(mat>=8 && mat<=10 && extra.z < -.99){
   float previousDecay=clamp(-extra.z-1.,0.,1.);
   float woodSkin=.90*smoothstep(.22,.82,previousDecay);
   surface.rgb=mix(surface.rgb,texture(atlas,vec3(uv,54.)).rgb,woodSkin);
 }
 '''+hook)
