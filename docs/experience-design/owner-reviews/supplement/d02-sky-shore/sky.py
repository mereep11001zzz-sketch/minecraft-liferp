"""Offline light, cloud and ocean-glint preview. One phase drives the whole celestial frame."""
from pathlib import Path
import math
import os
import sys
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
from shore_inputs import HERE, native_scene

W,H=704,336
TAU=2*np.pi
EYE=np.array([3.75,1.79,1.9],dtype='f')
FONTPATH='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
FONT=ImageFont.truetype(FONTPATH,16)
def clip(x):return np.clip(x,0,1)
def smooth(a,b,x):
    u=clip((x-a)/(b-a));return u*u*(3-2*u)
def mix(a,b,t):return np.asarray(a)+(np.asarray(b)-a)*np.asarray(t)[...,None]
def norm(vec):return vec / np.maximum(1e-8,np.linalg.norm(vec,axis=-1,keepdims=True))
def sun_vector(p):return np.array([np.cos(TAU*p),.56*np.sin(TAU*p),np.sqrt(1-.56**2)*np.sin(TAU*p)],dtype='f')
def palettes(p):
    elev=sun_vector(p)[1]
    day=smooth(-.095,.24,elev)
    dusk=(1-smooth(.025,.24,elev))*smooth(-.17,.005,elev)
    return (mix(mix([26,35,60],[166,206,223],day),[238,157,109],dusk),
            mix(mix([9,15,37],[83,155,205],day),[110,120,160],dusk*.65),day,dusk)

def noise_field(seed):
    g=np.random.default_rng(seed)
    arr=np.zeros((512,512),'f')
    for width,weight in [(44,1.5),(18,.78),(7,.35),(2.5,.13)]:
        field=gaussian_filter(g.standard_normal((512,512)).astype('f'),width,mode='wrap')
        arr+=field/(field.std()+1e-8)*weight
    return ((arr-arr.mean())/arr.std()).astype('f')
NOISE=[noise_field(7507),noise_field(9133)]
# Flat, cellular cloud contours at broad scale. Shadows use these same fields and displacements.
def layer(x,z,t,k,weather):
    scl=(.22,.14)[k]
    vx,vz=((13.,3.),(6.,-1.9))[k]
    # t is elapsed presentation seconds; all three weather controls share a wind clock.
    ix=np.floor((x+vx*t)*scl).astype('i')%512;iz=np.floor((z+vz*t)*scl).astype('i')%512
    val=NOISE[k][iz,ix]
    threshold=((.69,1.10),(-.42,.36),(-.72,-.02))[weather][k]
    if weather==2 and k==0:
        val=val*.56+.78*np.cos((x+z*.32+t*26)/1200-.60)
    alpha=smooth(threshold,threshold+.22,val)
    relief=clip((val-threshold)/2.1)
    return alpha,relief
def sky(r,p,t,weather,disc=True):
    horiz,zen,day,dusk=palettes(p);s=sun_vector(p);dot=(r*s).sum(axis=-1)
    elev=np.maximum(0,r[...,1])
    haze=smooth(0,.67,elev)
    c=mix(horiz,zen,haze)
    if weather:
        c=mix(c,mix([53,66,84],[131,149,155],day),.30 if weather==1 else .46)
    c+=np.maximum(0,dot)[...,None]**17*np.array([22,13,4])*(day*.6+dusk)
    if disc:
        # Square sun in tangent space; angular altitude and azimuth come from the same orbit.
        east=norm(np.cross([0,1,0],s)); up=np.cross(s,east)
        sunmask=(dot>.97)&(abs(r@east)<.031)&(abs(r@up)<.031)
        c=mix(c,[255,240,184],sunmask*.98)
    transmission=np.ones(elev.shape,'f')
    for k in [1,0]:
        y=(660,1650)[k];dist=np.minimum(33000,y/np.maximum(.012,elev))
        x=EYE[0]+r[...,0]*dist;z=EYE[2]+r[...,2]*dist
        a,vol=layer(x,z,t,k,weather)
        a*=smooth(.06,.26,elev)*(.65 if k else .97)
        cloudbase=([112,133,148],[95,112,127],[42,56,75])[weather]
        cloudlit=([247,247,223],[195,202,201],[114,129,144])[weather]
        ld=day*(.54 if k else .47)+.13*dusk
        base=mix([25,30,48],cloudbase,ld+.25)
        top=mix([37,43,63],cloudlit,day+.2*dusk)
        c=mix(c,mix(base,top,np.clip(.42+.65*vol-.12*k,0,1)),a)
        transmission*=1-a
    return c,transmission
def cloud_shadow(pos,p,t,weather):
    s=sun_vector(p);tr=np.ones(pos.shape[:-1],'f')
    if s[1]<=.02:return tr
    for k,y in enumerate((660,1650)):
        dist=(y-pos[...,1])/s[1]
        x=pos[...,0]+s[0]*dist; z=pos[...,2]+s[2]*dist
        a,_=layer(x,z,t,k,weather);tr*=1-a*(.45 if k else .72)
    return 1-(1-tr)*smooth(.035,.21,s[1])
rng=np.random.default_rng(359); catalog=norm(rng.normal(size=(3100,3))).astype('f')
strength=rng.uniform(.25,1,len(catalog))
# One recognizable, asymmetric close group travels rigidly with the rest.
group=norm(np.array([[.18,.59,.79],[.22,.62,.78],[.26,.60,.77],[.29,.65,.75],[.35,.66,.70],[.38,.71,.66]],'f'))
axis=np.array([0,-np.sqrt(1-.56**2),.56],dtype='f')
def turn(v,a):return v*np.cos(a)+np.cross(axis,v)*np.sin(a)+np.outer(v@axis,axis)*(1-np.cos(a))
def add_stars(c,p,tr):
    darkness=1-smooth(-.17,.015,sun_vector(p)[1])
    if darkness==0:return
    verts=turn(np.concatenate((catalog,group)),TAU*(p-.75))
    elev=np.rad2deg(np.arcsin(np.clip(verts[:,1],-1,1)));az=np.rad2deg(np.arctan2(verts[:,0],verts[:,2]))
    x=np.floor((az/210+.5)*W).astype(int);y=np.floor((45-elev)/74*H).astype(int)
    keep=(x>=0)&(x<W)&(y>=0)&(y<H)&(elev>2)
    x,y=x[keep],y[keep]
    mag=np.r_[strength,np.ones(len(group))][keep]*darkness*tr[y,x]*smooth(1,12,elev[keep])
    c[y,x,:]+=mag[:,None]*np.array([179,187,202])
class Scene:
    def __init__(self,buf):
        g=np.fromfile(buf,'f').reshape(H,W,30)
        self.r=np.ascontiguousarray(g[:,:,:3]);self.p=g[:,:,3:6];self.n=g[:,:,6:9];self.alb=g[:,:,9:12]
        mat=g[:,:,12];self.land=mat>=0;self.shadow=g[:,:,13:];self.water=(self.r[:,:,1]<0)&((~self.land)|(self.p[:,:,1]<0))
        wt=-EYE[1]/np.minimum(-.0001,self.r[:,:,1]);self.wp=EYE+self.r*wt[...,None]; self.dep=np.where(self.land,np.maximum(.02,-self.p[:,:,1]),8)
        self.wet=np.isin(mat,[0,3,4,9])&self.land
    def frame(self,p,t,weather):
        r=self.r;s=sun_vector(p);horiz,zen,day,dusk=palettes(p)
        c,tr=sky(r,p,t,weather)
        add_stars(c,p,tr)
        # Terrain cast shadows are sampled along the orbit at 17 altitudes and blended.
        angle=np.clip((p%1)*2,0,1)*16;lo=min(15,int(angle));sh=self.shadow[:,:,lo]*(1-angle+lo)+self.shadow[:,:,lo+1]*(angle-lo)
        light=cloud_shadow(self.p,p,t,weather)*sh*np.maximum(0,self.n@s)
        fill=(.16+.49*day+.065*dusk)*(1-.13*weather)
        terrain=self.alb*(fill+(.42*day+.18*dusk)*light)[...,None]
        terrain*=mix([.62,.74,1.12],[1.04,1.00,.93],day)
        terrain=np.where((self.wet&(self.p[:,:,1]<.32))[...,None],terrain*.76,terrain)
        c[self.land]=terrain[self.land]
        w=self.water
        wp=self.wp[w];rr=r[w]
        x,z=wp[:,0],wp[:,2]
        # This camera uses a low sea state. Breaking-wave comparisons keep their own archived mesh.
        a=.59*x+.11*z+.96*t;b=.18*x-.57*z-.65*t
        n=norm(np.stack((.09*np.cos(a)+.035*np.cos(b),np.ones_like(x),.04*np.cos(a)-.06*np.cos(b)),axis=-1))
        reflected=rr-2*np.sum(rr*n,axis=-1)[:,None]*n
        refl,_=sky(reflected,p,t,weather,False)
        angle=np.clip(-np.sum(rr*n,axis=-1),0,1)
        fres=.10+.46*(1-angle)**3
        water=mix(mix([10,25,40],[35,111,132],day),refl,fres)
        trans=np.exp(-self.dep[w]*1.45/(.23+angle*.77))*.79
        water=mix(water,terrain[w],trans*self.land[w])
        glint=np.maximum(0,reflected@s)**210
        shadow=cloud_shadow(wp,p,t,weather)
        water+=glint[:,None]*np.array([190,153,88])*(day+dusk)*shadow[:,None]
        distance=np.linalg.norm(wp-EYE,axis=-1)
        water=mix(water,horiz,.70*smooth(42,290,distance))
        c[w]=water
        return Image.fromarray(np.uint8(np.clip(c,0,255)))
def movie(name,size,fps):
    return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pixel_format','rgb24','-s',f'{size[0]}x{size[1]}','-r',str(fps),'-i','pipe:0','-an','-c:v','libx264','-threads','2','-crf','23','-pix_fmt','yuv420p','-movflags','+faststart',str(HERE/name)],stdin=subprocess.PIPE)
def tag(im,caption):
    frame=Image.new('RGB',(im.width,im.height+32),'#152a32');frame.paste(im)
    ImageDraw.Draw(frame).text((12,im.height+4),caption,font=FONT,fill='#e3e6d6')
    return frame
def main(work):
    scene=Scene(work/'sky.bin')
    fps=12;n=193
    with movie('coast-day.mp4',(W,H+32),fps) as out:
        for i in range(n):
            phase=.014+i/(n-1);t=i/fps; frame=scene.frame(phase,t,0)
            if i in (0,48,93,143,192):frame.save(HERE/f'clock-{i:03}.jpg',quality=88)
            elev=sun_vector(phase)[1]
            rising=np.cos(TAU*phase)>0
            if elev<-.16:caption='夜'
            elif elev<-.02:caption='夜明け前' if rising else '日没後'
            elif elev<.29:caption=('翌朝' if phase>=1 else '朝') if rising else '夕'
            else:caption='昼' 
            out.stdin.write(tag(frame,f'砂浜　｜　{caption}　　 世界時計の位相  {phase:.3f}　　 東は右・西は左').tobytes())
        out.stdin.close()
        if out.wait():raise RuntimeError('film encode')
    p=.23
    for weather,txt in enumerate(('clear','cloud','front')):
        scene.frame(p,2,weather).save(HERE/f'weather-{txt}.jpg',quality=88)
    size=(W,H//2+32)
    with movie('coast-front.mp4',size,fps) as out:
        for i in range(73):
            t=i/fps
            pair=Image.new('RGB',(W,H//2));pair.paste(scene.frame(p,t,0).resize((W//2,H//2),Image.Resampling.LANCZOS));pair.paste(scene.frame(p,t,2).resize((W//2,H//2),Image.Resampling.LANCZOS),(W//2,0))
            frame=tag(pair,'晴天　｜　時計位相 0.230')
            ImageDraw.Draw(frame).text((W//2+12,H//2+4),'嵐前　｜　同じ日射角・水位',font=FONT,fill='#e3e6d6')
            out.stdin.write(frame.tobytes())
        out.stdin.close()
        if out.wait():raise RuntimeError('weather comparison encode')
if __name__=='__main__':main(Path(sys.argv[1]))
