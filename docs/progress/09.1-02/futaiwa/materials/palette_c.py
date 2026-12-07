"""Futaiwa material comparison C, applied to B's atlas without changing alpha, UV or lighting.

Input textures are the owner's Minecraft Java edition 26.1.2 block PNGs, not included in the study.
Native 16 px tiles repeat at one metre; a material tile covers four metres.
"""
from pathlib import Path
import hashlib
import json
import os

import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt

HERE = Path(__file__).resolve().parent
LUMA = np.array([.2126, .7152, .0722])
# layer -> (source, centre RGB, retained source-contrast, retained colour residual, old low-frequency fraction).
TREATMENT = {
    0: ('dirt', None, 1, 1, 0),
    1: ('grass_block_top', (122,144,78), .50, .12, .25),
    2: ('dirt_path_top', (180,136,90), .93, .63, .26),
    3: ('dirt', (136,107,81), .53, .63, .19),
    4: ('gravel', (157,151,139), .68, .66, .40),
    5: ('stone', None, 1, 1, 0),
    7: ('grass_block_top', (138,139,83), .47, .12, .28),
    8: ('oak_log', (116,101,77), .65, .60, .15),
    9: ('spruce_log', (106,88,66), .79, .65, .17),
    11: ('oak_leaves', (78,101,61), .58, .10, .17),
    12: ('spruce_leaves', (63,90,64), .55, .14, .17),
    13: ('birch_leaves', (81,105,65), .60, .19, .17),
    23: ('oak_leaves', (84,108,64), .48, .10, .38),
    24: ('spruce_leaves', (71,98,69), .48, .14, .38),
    25: ('birch_leaves', (85,111,67), .50, .16, .38),
    53: ('podzol_top', (123,91,58), .70, .76, 0),
}

def native_dir(block_textures=None):
    return Path(block_textures or os.environ.get('LEAF5_BLOCK_TEXTURES') or HERE/'sources')

def native(name,block_textures=None):
    file=native_dir(block_textures)/(name+'.png')
    with Image.open(file) as im:
        if im.size!=(16,16):
            raise ValueError(f'{file}: requires the original 16 × 16 block texture')
        return np.asarray(im.convert('RGBA')).copy()

def opaque_color(arr):
    rgb=arr[:,:,:3].astype(np.float64)
    valid=arr[:,:,3]>=108
    if not valid.all():
        # Carry nearby observed leaf pigment into holes in the donor bitmap, on a periodic tile.
        # Alpha is taken exclusively from B so the B and C shadows have identical topology.
        mask=np.tile(valid,(3,3));rgb3=np.tile(rgb,(3,3,1));idx=distance_transform_edt(~mask,return_distances=False,return_indices=True)
        rgb=rgb3[idx[0],idx[1]][16:32,16:32]
    return rgb

def apply_atlas(base,block_textures=None):
    if base.dtype!=np.uint8 or base.shape[0]<54 or base.shape[1:]!=(64,64,4):
        raise ValueError('Expected saved B 64 × 64 RGBA tile array')
    dest=base.copy()
    verified=json.loads((HERE/'reference-hashes.json').read_text())
    for mid,(name,centre,contrast,residual,oldweight) in TREATMENT.items():
        src=native(name,block_textures)
        if hashlib.sha256(src.tobytes()).hexdigest()!=verified[name]['rgba_sha256']:
            raise ValueError(f'{name}: decoded pixels differ from the fixed reference')
        rgb=opaque_color(src)
        if centre is None:
            dest[mid,:,:,:3]=np.tile(rgb,(4,4,1)).astype(np.uint8)
            continue
        sample=rgb[src[:,:,3]>107];avg=sample.mean(0)
        luma=(rgb-avg)@LUMA
        # Retain the log motif while suppressing isolated contrasting points; no rescaling.
        if mid in (8,9):
            luma=.70*luma+.15*np.roll(luma,-1,0)+.15*np.roll(luma,1,0)
        chromatic_residual=(rgb-avg)-((rgb-avg)@LUMA)[:,:,None]
        delta=luma[:,:,None]*contrast+chromatic_residual*residual
        rgb=np.tile(centre+delta,(4,4,1))
        if mid in (1,2,3,4,7):
            # Stagger the source pattern with two smooth world-tile masks, both periodic over four metres.
            # No interpolated texels or UV stretch; the three motifs are 16 px/m at all positions.
            yy,xx=np.indices((64,64));tau=np.pi*2
            phase1=(.44*np.sin(tau*xx/64+.37)+.37*np.cos(tau*yy/64-.62)
                    +.20*np.sin(tau*(xx+yy)/64))
            phase2=(.49*np.cos(tau*(xx-yy)/64-.24)+.40*np.sin(tau*yy/64+.92))
            w1=np.clip((phase1+.17)/.35,0,1);w1=w1*w1*(3-2*w1)
            w2=np.clip((phase2+.10)/.40,0,1);w2=w2*w2*(3-2*w2)
            m1=np.tile(np.roll(np.rot90(centre+delta,2 if mid==2 else 1),(3,6),axis=(0,1)),(4,4,1))
            m2=np.tile(np.roll(np.flip(centre+delta,axis=1),(7,2),axis=(0,1)),(4,4,1))
            rgb=(1-w1[:,:,None])*rgb+w1[:,:,None]*m1
            rgb=(1-w2[:,:,None])*rgb+w2[:,:,None]*m2
        if oldweight:
            b=base[mid,:,:,:3].astype(float);m=base[mid,:,:,3]>107
            rgb=(1-oldweight)*rgb+oldweight*(np.asarray(centre)+b-b[m].mean(0))
        dest[mid,:,:,:3]=np.clip(np.rint(rgb),0,255).astype('uint8')
    if not np.array_equal(dest[:,:,:,3],base[:,:,:,3]):
        raise AssertionError('B alpha boundary changed')
    return dest

def apply_fragment(source):
    before='vec3(.46,.36,.23),smoothstep(.38,.74,field.a)*duff*.48'
    after='texture(atlas,vec3(uv,53.)).rgb,smoothstep(.38,.74,field.a)*duff*.48'
    if source.count(before)!=1:
        raise ValueError('Requires original litter mask from pre-existing B floor shader')
    return source.replace(before,after)
