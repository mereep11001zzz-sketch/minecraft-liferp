"""D25 winter test at D01's revised ridge. Snow is an appearance layer for this view."""
import argparse
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import numpy as np
from PIL import Image
from scipy.ndimage import maximum_filter, median_filter

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'d01-ridge-shore'))
import ridge

def winter(name,label,rgb,depth,ids,rays,eye):
    if (name,label)!=('normal','after'):
        return
    keep=depth>0
    pos=eye+rays/np.maximum(depth[:,:,None],.0005)
    px,pz=pos[:,:,0],pos[:,:,2]
    x,z=np.clip((px*2).astype(int),0,223), np.clip((pz*2).astype(int),0,255)
    top=np.full((256,224),-1e4)
    np.maximum.at(top,(z[keep],x[keep]),pos[:,:,1][keep])
    local_top=maximum_filter(top,size=3)
    cover=np.clip(1-(local_top[z,x]-pos[:,:,1]-.18)/2.1,.06,1)
    dy=np.gradient(pos,axis=0); dx=np.gradient(pos,axis=1)
    normal=np.cross(dx,dy);normal/=np.maximum(np.linalg.norm(normal,axis=-1,keepdims=True),1e-9)
    normal*=np.where((normal*rays).sum(axis=2)<0,1.,-1.)[:,:,None]
    pitch=np.clip(median_filter(normal[:,:,1],3),0,1)
    # Texels follow world coordinates, including the branch height; the two states
    # reuse identical normals, wind direction, incoming light and camera.
    ix=np.floor(px*16);iz=np.floor(pz*16);iy=np.floor(pos[:,:,1]*16)
    cluster=.50+.22*np.sin(np.floor(ix/3)*.64+np.floor(iz/3)*.27)+.18*np.cos(np.floor(iy/3)*.75+np.floor(iz/5)*.5)
    exposed=pitch*(.47+.53*cover)
    for weather,threshold in [('rest',.67),('after',.36)]:
        mask=keep&(exposed>threshold+(cluster-.5)*.29)
        white=np.stack([208+23*pitch+6*cluster,218+20*pitch+5*cluster,220+20*pitch+4*cluster],axis=-1)
        frame=rgb.copy(); frame[mask]=np.clip(white[mask]*(.84+.16*cover[mask,None]),0,255).astype('u1')
        Image.fromarray(frame).save(HERE/f'upland-{weather}.jpg',quality=91,subsampling=0)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('accepted',type=Path);p.add_argument('plants',type=Path);a=p.parse_args()
    with TemporaryDirectory() as scratch:
        ridge.HERE=Path(scratch)
        ridge.main(a.accepted,a.plants,observe=winter)
