"""Review visibility difference and an independent rock-coast transect; no runtime code."""
import csv
from pathlib import Path
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt

HERE=Path(__file__).resolve().parent
base=np.array(Image.open(HERE/'b-eye.jpg')).astype(float)
new=np.array(Image.open(HERE/'new-eye.jpg')).astype(float)
# JPEG boundary noise is suppressed. This map shows changed visible pixels, not collision.
changed=np.abs(new-base).max(axis=2)>28
gray=np.mean(new,axis=2)
overlay=np.stack([gray]*3,axis=-1)*.57+70
overlay[changed]=new[changed]*.4+np.array([221,110,49])*.6
Image.fromarray(overlay.clip(0,255).astype('uint8')).save(HERE/'change-eye.jpg',quality=92)

source=HERE.parents[2]/'owner-reviews/supplement/d01-landscape/render/archived-coast-rock.npz'
tri=np.load(source)['xyz']
up=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])[:,1]>1e-9
x=50.25
tri=tri[up & (tri[:,:,0].min(1)<=x) & (tri[:,:,0].max(1)>=x)]
positions=[]
for z in np.arange(46.25,68.5,.25):
    subset=tri[(tri[:,:,2].min(1)<=z)&(tri[:,:,2].max(1)>=z)]
    heights=[]
    for a,b,c in subset:
        m=np.array([(b-a)[[0,2]],(c-a)[[0,2]]]).T
        u,v=np.linalg.solve(m,np.array([x,z])-a[[0,2]])
        if u>=-1e-8 and v>=-1e-8 and u+v<=1+1e-8:
            heights.append(a[1]+(b-a)[1]*u+(c-a)[1]*v)
    if heights:
        positions.append([x,z,max(heights)])
with (HERE/'shore.csv').open('w',newline='') as f:
    writer=csv.writer(f);writer.writerow(['x_m','z_m','visible_top_m'])
    writer.writerows(positions)
a=np.array(positions)
fig,ax=plt.subplots(figsize=(7,2.9),layout='constrained')
ax.fill_between(a[:,1],56.9,a[:,2],step='mid',color='#8a9280')
for height,c in [(59.5,'#369baa'),(60.5,'#355e88')]:
    ax.axhline(height,color=c,lw=1.4,label=f'Y = {height} m')
ax.set(xlabel='World Z (m) | X = 50.25 m',ylabel='Y (m)',ylim=(57,63.2),xlim=(46.25,68.25))
ax.legend(frameon=False);ax.grid(alpha=.15)
fig.savefig(HERE/'shore.svg',metadata={'Date':None})
