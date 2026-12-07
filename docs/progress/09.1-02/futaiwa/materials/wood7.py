"""Futaiwa design renderer: metric bark pigments. Layer selection does not affect depth."""
from pathlib import Path
import math
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageDraw
LUMA=np.array([.2126,.7152,.0722])
START=176;SIDE=64
def source(block,name):
    img=np.asarray(Image.open(Path(block)/(name+'.png')).convert('RGB'))
    if img.shape!=(16,16,3):raise ValueError(name+' is not the original 16px texture')
    return img
def wrap_stroke(d,pts,v,width=1):
    for dx in (-64,0,64):
        for dz in (-64,0,64):
            d.line([(x+dx,y+dz) for x,y in pts],fill=int(v),width=width)
def shape(sp,m,tex):
    """Three bark textures per botanical group, four metric metres per tile."""
    X,Y=np.meshgrid(np.arange(64),np.arange(64))
    rng=np.random.default_rng(72340+57*sp+631*m)
    if sp==1 and m==0:return np.tile(source(tex,'spruce_log').astype('i2')+[49,54,55],(4,4,1)).astype('u1')
    y=gaussian_filter(rng.normal(size=(64,64)),((4.5,1.55) if sp!=2 else (2.4,2.2)),mode='wrap')
    wave=(y-y.mean())/y.std()
    # Source pixels remain 1/16m. Stagger starting rows in longitudinal strips;
    # tier changes are per-strip and do not form one transverse joint round the tree.
    donor=source(tex,'oak_log' if sp==0 else 'spruce_log')
    band=np.floor((X+1.8*np.sin(2*np.pi*Y/64))/4.6).astype(int)
    tier=np.floor((Y+9*np.sin(2*np.pi*(X//6)/11))/13).astype(int)
    uu=(X+3*band+7*tier+m*3)%16;vv=(Y+rng.integers(0,16,96)[(band+31)%96]+3*tier)%16
    native=donor[vv,uu].astype(float)@LUMA
    native=(native-native.mean())/max(1,native.std())
    # Midtone modulation is visible inside a plate; broken grooves carry its boundary.
    n=np.clip(np.round(123+(8.0 if sp==1 else 6.0)*native+6.8*wave),95,151).astype('u1')
    im=Image.fromarray(n);d=ImageDraw.Draw(im)
    if sp==0:
        for i in range(76+10*m):
            x,y=map(int,rng.integers(64,size=2));ln=int(rng.integers(4,11+2*m));s=int(rng.choice([-1,1]));bend=int(rng.integers(2,5))
            ps=[(x,y),(x,y+bend),(x+s,y+bend+1),(x+s,y+ln-2),(x+2*s,y+ln)]
            wrap_stroke(d,ps,int(rng.integers(82,107)),1+int(m==2 and i%13==0))
            if i%3==0:wrap_stroke(d,[(x+1,y+1),(x+1,y+bend),(x+1+s,y+bend+1)],int(rng.integers(143,157)))
            if i%4==0:wrap_stroke(d,[(x+s,y+ln-3),(x+2*s,y+ln-2),(x+2*s,y+ln+1)],100)
    elif sp==1:
        for i in range(77+5*m):
            x,y=map(int,rng.integers(64,size=2));s=int(rng.choice([-1,1]));ln=int(rng.integers(3,9+m*2));wrap_stroke(d,[(x,y),(x,y+ln-2),(x+s,y+ln)],int(rng.integers(96,109)))
            if i%5==0:wrap_stroke(d,[(x+1,y),(x+1,y+ln-4)],146)
    else:
        for i in range(102+6*m):
            x,y=map(int,rng.integers(64,size=2));ln=int(rng.integers(2,5+int(m==2)));short=int(rng.integers(0,2))
            wrap_stroke(d,[(x,y),(x+ln-short,y),(x+ln,y+short)],int(rng.integers(88,110)))
            if i%4==0:wrap_stroke(d,[(x+1,y+1),(x+ln-1,y+1)],145)
    val=np.asarray(im).astype(float)
    # Low-count steps common to the three authored families. Chlorophyll and lichen
    # are separate materials; do not add green highlights to bark.
    ramp=np.array([-34,-26,-18,-11,-5,1,8,15,22,28])
    n=ramp[np.digitize(val,[91,99,106,113,119,125,132,139,146])]
    median_xy=np.array([[112,99,78],[110,93,74],[110,108,88]])[sp]
    return np.uint8(np.clip(median_xy+(n[:,:,None]*np.array([1,.95,.83])).round(),0,255))
def apply_atlas(atlas,block_textures,regional_rgb=(0,0,0),species_rgb=None):
    if atlas.shape[0]<176:raise ValueError('Apply the pinned ground boundary atlas before wood')
    out=np.zeros((max(len(atlas),185),64,64,4),'u1');out[:len(atlas)]=atlas
    for sp in range(3):
        name=('wind_oak','ridge_pine','water_alder')[sp]
        off=np.array(regional_rgb)+np.array((species_rgb or {}).get(name,(0,0,0)))
        if off.shape!=(3,) or not np.array_equal(off,off.astype('i2')):raise ValueError('Use an integer RGB offset')
        for m in range(3):
            tag=START+sp*3+m;tile=shape(sp,m,block_textures).astype('i2')+off
            if tile.min()<0 or tile.max()>255:raise ValueError('Requested offset clips the source pattern')
            out[tag,:,:,:3]=tile;out[tag,:,:,3]=255
    return out
def apply_fragment(src):
    hook='float lit=dot(n,sunDir);'
    if src.count(hook)!=1:raise ValueError('Wrong saved material source')
    return src.replace(hook,'''if(mat>=8 && mat<=10 && extra.x>=175.5 && extra.x<184.5 && extra.z>-.99){
        surface.rgb=texture(atlas,vec3(uv,round(extra.x))).rgb;
    }
    '''+hook)
