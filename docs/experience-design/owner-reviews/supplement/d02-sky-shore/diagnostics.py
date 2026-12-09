"""Reproduce the sky baseline, star trace and the display-clock checks used in the booklet."""
from pathlib import Path
import json, sys
import numpy as np
from PIL import Image
import sky
from sky import HERE, W,H

def archived_sky(r):
    # Transcription of sky(V d), phase-02-wave-source.zip/source/terrain.hpp.
    near=np.array([169,202,214]);top=np.array([111,169,196])
    y=r[...,1];c=sky.mix(near,top,sky.clip(y*1.8));z=r[...,2]*60/np.maximum(.00001,y);x=r[...,0]*60/np.maximum(.00001,y)
    a=np.floor(x/21).astype(np.uint32);b=np.floor(z/19).astype(np.uint32)
    seed=a*np.uint32(2654435761)^b*np.uint32(2246822519)^np.uint32((125789*3266489917)%2**32)
    seed^=seed>>15;seed*=np.uint32(0x85ebca6b);seed^=seed>>13
    ok=((seed&65535)/65536>.955)&(y>.065)&(y<.6)&((x/21)%1>.05)&((x/21)%1<.88)&((z/19)%1>.13)&((z/19)%1<.82)
    return sky.mix(c,[232,235,221],ok*.64)

def main(work):
    scene=sky.Scene(work/'sky.bin');p=.23;t=2.
    c=np.array(scene.frame(p,t,0));m=(~scene.land)&(~scene.water)
    c[m]=np.uint8(np.clip(archived_sky(scene.r)[m],0,255));Image.fromarray(c).save(HERE/'weather-baseline.jpg',quality=87)
    rows=[]
    for i in (0,48,93,125,134,143,153,178,186,192):
        phase=.014+i/192;t=i/12;sun=sky.sun_vector(phase)
        verts=sky.turn(sky.group,sky.TAU*(phase-.75))
        az=np.degrees(np.arctan2(verts[:,0],verts[:,2]));el=np.degrees(np.arcsin(verts[:,1]))
        px=np.floor((az/210+.5)*W).astype(int);py=np.floor((45-el)/74*H).astype(int)
        _,tr=sky.sky(verts,phase,t,0);fade=1-sky.smooth(-.17,.015,sun[1]);a=[]
        for k,(x,y) in enumerate(zip(px,py)):
            vis=x>=0 and x<W and y>=0 and y<H and el[k]>0
            a.append(dict(star=chr(65+k),visible_position=bool(vis),xy=[int(x),int(y)],cloud_transmission=round(float(tr[k]),4),sky_visibility=round(float(tr[k]*fade),4)))
        rows.append(dict(frame=i,seconds=t,phase=phase,sun_altitude_deg=float(np.degrees(np.arcsin(sun[1]))),sun_east_south_deg=float(np.degrees(np.arctan2(sun[0],sun[2]))),angular_separation_AB_deg=float(np.degrees(np.arccos(np.clip(verts[0]@verts[1],-1,1)))),stars=a))
        if i in (125,134,153,186):
            scene.frame(phase,t,0).save(HERE/f'clock-{i:03}.jpg',quality=87)
    (HERE/'sky-check.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main(Path(sys.argv[1]))
