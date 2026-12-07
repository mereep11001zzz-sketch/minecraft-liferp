"""Material layers of the offline grass and flower comparison. Native density 16 pixels/metre."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter
# Muted chlorophyll greens align with the assembled F7 canopy and grass, independently of lighting.
RGB={205:(116,137,65),206:(119,143,77),207:(143,151,86),208:(162,145,81),
     209:(100,132,72),210:(119,142,77),211:(219,216,174),212:(221,177,71),213:(162,122,57),214:(160,159,89),215:(110,132,74)}
def apply_atlas(atlas,block_textures=None):
 out=np.zeros((max(len(atlas),216),64,64,4),'u1');out[:len(atlas)]=atlas
 for material,rgb in RGB.items():
  rng=np.random.default_rng(6260+material)
  amp=5 if material>=211 else 7
  noise=gaussian_filter(rng.normal(size=(64,64)),(.85,1.9) if material<=210 else (1.05,1.15),mode='wrap')
  q=np.digitize(noise/max(noise.std(),1.e-8),[-1.30,-.39,.68,1.57])-2
  out[material,:,:,:3]=np.array(rgb)+amp*q[:,:,None];out[material,:,:,3]=255
 return out
