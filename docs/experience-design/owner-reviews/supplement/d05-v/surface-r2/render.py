"""Offline design plates. Read the original volcano field and the 3301c22 design patch."""
from pathlib import Path
import argparse
import os
import subprocess
import sys
import zipfile
import numpy as np
from scipy.ndimage import distance_transform_edt, gaussian_filter
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[3] / 'phase-02-volcanic-access-source.zip'
STEP = 1/16
# New surface detail is confined to the part of the basin that contains lava and its tributary.
WINDOW = (slice(215,896),slice(528,1100))

def unit_interval(a):
    t = np.clip(a, 0, 1)
    return t*t*(3-2*t)

def hash2(i,j):
    return np.mod(np.sin(i*91.77+j*317.07+3.1)*43758.5453,1)

def kernel(x,z,width,depth):
    # Deliberately connected pigment islands, usually several texels across.
    u = x/width + .32*np.sin(z*1.9+x*.4)
    v = z/depth + .21*np.cos(x*2.4)
    return hash2(np.floor(u),np.floor(v))

def nearest_plate(x,z):
    u=x/.82+.23*np.sin(z*1.15);v=z/.95+.26*np.sin(x*1.47)
    first=np.full(x.shape, 100.);second=first.copy()
    owner_x=np.zeros_like(x);owner_z=owner_x.copy();du=owner_x.copy();dv=owner_x.copy()
    for i in (-1,0,1):
        for j in (-1,0,1):
            ix=np.floor(u)+i; iz=np.floor(v)+j
            a=u-(ix+.17+.66*hash2(ix,iz)); b=v-(iz+.17+.66*hash2(iz+19,ix))
            d=a*a+b*b
            second=np.minimum(second,np.maximum(first,d))
            select=d<first
            owner_x=np.where(select,ix,owner_x);owner_z=np.where(select,iz,owner_z)
            du=np.where(select,a,du);dv=np.where(select,b,dv)
            first=np.minimum(first,d)
    return second-first,hash2(owner_x,owner_z),du,dv

def shade(height):
    nz,nx=np.gradient(gaussian_filter(height,1.4),STEP)
    dot=(.86-.42*nx-.31*nz)/np.sqrt(1+nx**2+nz**2)
    return .56+.52*np.clip(dot,0,1)

def render_land(study):
    """A loose scree skin on distant slopes; preserve all fixed supports and reviewed banks."""
    x,z=study.x,study.z
    fixed=study.land
    full_lobe,_=study.shape(1)
    from_lobe=distance_transform_edt(~full_lobe)*STEP
    # The entire in-use local terrace (including the old return and side ravine) stays fixed.
    keep_west=((x+2.1)/4.5)**2+((z-2.5)/5.4)**2
    blend=unit_interval((from_lobe-.85)/1.7)*unit_interval((keep_west-1.)/.70)
    blend*=np.where(study.side,unit_interval((study.wd-.82)/1.3),1)
    # Preserve selected exposed brows; fill the thin weathered slope between them.
    brow=unit_interval((.44*study.coarse+.24*np.sin(x*.49+z*.32)-.40)/.57)
    delta=np.clip(gaussian_filter(fixed,8.)-fixed,-.115,.115)
    display=fixed+blend*delta*(1-.88*brow)
    assert np.array_equal(display[full_lobe],fixed[full_lobe])
    return display

def terrain(study,display):
    x,z=study.x,study.z; h=display
    # Grain and oxidation follow irregular lenses, without adding height or changing supports.
    long=kernel(x+.23*z,z,.43,.24)
    ash=kernel(x,z,.26,.56)
    large=.44*study.coarse+.37*np.sin(x*.33+z*.26)
    rust=(large+.28*(long-.5))>.16
    dark=(large+.22*(ash-.5))<-.18
    colors=np.full((*h.shape,3),0,dtype=np.float32)
    colors[:]=[108,96,89]
    colors[rust]=[119,97,84]; colors[dark]=[93,86,87]
    f=6*(long>.55)-5*(ash<.30)+3*(kernel(x,z,.125,.25)>.86)
    # Preserve original direction and intensity for all states; no directional light is painted in.
    return np.clip((colors+f[:,:,None])*shade(h)[:,:,None],0,255).astype('uint8')

def rgb(colors,indices):
    return np.asarray(colors,dtype=float)[indices]

def surface(study,stage,old,foot,thick,water=False,glow=False):
    x,z=study.x[WINDOW],study.z[WINDOW]
    base=study.land[WINDOW]; mask=foot[WINDOW]; top=old[WINDOW].copy()
    margin=np.maximum(0,distance_transform_edt(mask)-1)*STEP
    gap,seed,dx,dz=nearest_plate(x,z)
    crack=1-unit_interval((gap-.020)/.15)
    island=kernel(x,z,.25,.1875)
    # Arcs bend around the axis of each lobe; the second branch breaks transverse repetition.
    cross=x-study.center(z)
    folds=np.cos(z*3.55-.98*cross**2+.53*np.sin(z*1.23)+.26*np.sin(x*4))
    ridges=unit_interval((folds+.12)/1.12)
    slip=kernel(x-.19*np.sin(z*1.6),z,.1875,.50)
    if stage==0:
        geom=.17*ridges*(.75+.25*np.cos(cross*1.7))-.06+.09*np.cos(2.1*cross)
        code=(np.floor(ridges*2.95)+(slip>.67)*1).astype(int)
        pig=rgb([[71,40,42],[99,53,46],[123,65,51],[149,83,61]],code)
        # Hot exposed skin, swept ribs and much narrower charcoal strings.
        pig[(folds<-.82)&(slip>.46)]=[72,52,54]
        energy=.48+.42*ridges
    elif stage==1:
        tilt=(seed-.50)*dx*.36+(.5-hash2(seed*91,3))*dz*.20
        rim=unit_interval((.34-gap)/.20)*(1-crack)
        geom=(.09+tilt+.16*rim)*(1-crack)-.22*crack
        code=np.clip(np.floor(seed*2.7)+(island>.74),0,3).astype(int)
        pig=rgb([[55,54,63],[69,65,73],[82,74,77],[94,81,78]],code)
        pig=np.where((rim>.57)[:,:,None],pig+14,pig)
        pig=np.where((crack>.54)[:,:,None],[53,35,41],pig)
        energy=crack**2*(.61+.30*slip)
    else:
        # Joined rock: a broad, low lobe with common shoulders; shallow inherited creases.
        geom=.035*(ridges-.5)-.028*crack+.013*(island-.5)
        code=(np.floor(slip*1.9)+(island>.53)+(kernel(x,z,.5,.375)>.80)).astype(int)
        pig=rgb([[74,72,80],[85,80,85],[96,88,88],[104,94,90]],code)
        scar=(crack>.69)&(slip>.51)
        pig[scar]=[73,68,74]
        geom*=unit_interval(margin/.42)
        energy=np.zeros_like(x)
    # Keep the stored mass envelope; retain the original bed and hold both fixed banks.
    movable=unit_interval(margin/.36)*mask
    delta=np.where(mask,geom,0)
    if stage==2: delta*=movable
    proposed=top+delta
    proposed=np.where(mask,np.maximum(proposed,base+.0),top)
    balance_weight=movable*unit_interval((top-base-.21)/.25)
    displacement=np.sum(proposed-top)
    proposed-=balance_weight*displacement/np.sum(balance_weight)
    assert abs(np.sum(proposed-top)*STEP**2)<1e-5
    assert np.all(proposed[mask]>=base[mask]-1e-6)
    wet=study.side[WINDOW]&(study.wd[WINDOW]<.46)&~mask if water else np.zeros_like(mask)
    cap=np.zeros_like(mask)
    if water:
        # Only the lava cells reached from the rivulet's actual endpoint form a quench skin.
        cap=mask & (distance_transform_edt(~wet)*STEP<=.37)
        quench=(.105+.057*(island>.51))*cap
        proposed+=quench
        # Local rounding increases skin thickness at the expense of the connected underside.
        # Only skin geometry is illustrated; no new mass lot is created by this water overlay.
        pocket=mask & ~cap & (distance_transform_edt(~cap)*STEP < .85) & (proposed-base>.37)
        if np.any(quench):
            assert np.any(pocket)
            proposed[pocket]-=quench.sum()/pocket.sum()
        pig=np.where(cap[:,:,None],rgb([[93,99,102],[112,114,112]],(island>.53).astype(int)),pig)
        energy=np.where(cap,energy*.10,energy)
        # A thin rivulet follows the recorded inlet bed; taper its depth to zero at the banks.
        wet_width=unit_interval(1-study.wd[WINDOW]/.46)
        depth=.125*wet_width
        proposed=np.where(wet,base+depth,proposed)
    if glow: pig+=energy[:,:,None]*[190,94,19]
    light=shade(proposed)+(energy*.36 if glow else 0)
    colors=np.clip(pig*light[:,:,None],0,255).astype('uint8')
    if water:
        shallow=unit_interval((study.wd[WINDOW]-.18)/.28)
        ripples=(np.cos(3*x+7*z)>.82)&(island>.44)
        dry_tint=np.array([100,88,84])[None,None,:]+(island-.5)[:,:,None]*14
        tint=np.array([47,104,119])[None,None,:]
        water_rgb=(1-shallow[:,:,None])*tint+shallow[:,:,None]*dry_tint+ripples[:,:,None]*[18,17,14]
        colors=np.where(wet[:,:,None],water_rgb,colors).astype('uint8')
    return proposed,colors,mask|wet,cap

def prepare(work):
    with zipfile.ZipFile(SOURCE) as archive:
        for name in ('volcano/study.py','volcano/view.cpp'):
            archive.extract(name,work)
    src=work/'volcano'
    subprocess.run(['patch','--batch','-p0','-i',str(HERE.parent/'lava.patch')],cwd=src,check=True)
    subprocess.run(['patch','--batch','-p0','-i',str(HERE/'vertical-uv.patch')],cwd=src,check=True)
    subprocess.run(['g++','-O3','-std=c++17','view.cpp','-o','render'],cwd=src,check=True)
    sys.path.insert(0,str(src))
    import study
    return src,study

def draw(src,data,color,stage,camera,target,material=None):
    data.astype('float32').tofile(src/'field.tmp'); color.tofile(src/'color.tmp')
    extra=[]
    if material is not None:
        material.astype('uint8').tofile(src/'material.raw');extra=[str(src/'material.raw')]
    subprocess.run([str(src/'render'),str(src/'field.tmp'),str(src/'color.tmp'),str(src/'plate.ppm'),
        str(data.shape[1]),str(data.shape[0]),str(stage),str(camera),*extra],check=True)
    pic=Image.open(src/'plate.ppm').convert('RGB')
    pic.save(target,quality=89,subsampling=0,optimize=True)

def save_sample(work,stage,x,z,land,top,foot,cut):
    row=np.argmin(abs(z[:,0]-cut))
    wanted=(x[row]>=-2)&(x[row]<=6.5)
    np.savetxt(work/f'cut-{cut}-{stage}.csv',np.stack([x[row,wanted],land[row,wanted],top[row,wanted],foot[row,wanted]],axis=1),
               delimiter=',',fmt='%.5f',header='x_m,bed_m,top_m,is_lava',comments='')

def images(work):
    src,study=prepare(work)
    old_land=study.land; land_skin=render_land(study); base_colors=terrain(study,land_skin)
    draw(src,land_skin,base_colors,0,0,HERE/'fixed-basin.jpg',np.zeros_like(old_land,dtype='uint8'))
    for stage in range(3):
        # Obtain the exact 3301c22 surface, body colour and cropped camera for comparison.
        study.build(stage,False,'edge-old.ppm',False)
        Image.open(src/'edge-old.ppm').save(work/f'old-edge-{stage}.jpg',quality=89,subsampling=0)
        old=np.fromfile(src/'field.tmp',np.float32).reshape(old_land.shape).astype(float)
        old_col=np.fromfile(src/'color.tmp',np.uint8).reshape((*old_land.shape,3))
        mask,thick=study.shape(stage)
        # Registered control: archived lava retains its original top/side texels. Only the
        # common land and sky are taken from R2 so the A/B isolate the lava revision.
        control_field=np.where(mask,old,land_skin)
        control_color=np.where(mask[:,:,None],old_col,base_colors)
        draw(src,control_field,control_color,stage,0,work/f'old-wide-{stage}.jpg',mask*255)
        for glow in (False,True):
            h,c,active,_=surface(study,stage,old,mask,thick,glow=glow)
            field=land_skin.copy();field[WINDOW]=np.where(active,h,field[WINDOW])
            colors=base_colors.copy();colors[WINDOW]=np.where(active[:,:,None],c,colors[WINDOW])
            draw(src,field,colors,stage,0,work/f'wide-{stage}-{int(glow)}.jpg',mask*(stage+1))
            if not glow:
                # 2 × 2 metres of the same upper surface at Z=8; retain every source texel.
                iz=int((8+20)*16); ix=int((study.center(8)+44)*16)
                Image.fromarray(colors[iz-16:iz+16,ix-16:ix+16]).resize((288,288),Image.Resampling.NEAREST).save(work/f'pixels-{stage}.png')
                draw(src,field,colors,stage,2,work/f'edge-{stage}.jpg',mask*(stage+1))
                save_sample(work,stage,study.x,study.z,old_land,np.where(mask,field,old_land),mask,2)
                save_sample(work,stage,study.x,study.z,old_land,np.where(mask,field,old_land),mask,8)
                if stage==1:
                    draw(src,field,colors,stage,1,work/'contact-off.jpg',mask*(stage+1))
        if stage==1:
            h,c,active,cap=surface(study,stage,old,mask,thick,water=True)
            assert np.any(cap)
            field=land_skin.copy();field[WINDOW]=np.where(active,h,field[WINDOW])
            colors=base_colors.copy();colors[WINDOW]=np.where(active[:,:,None],c,colors[WINDOW])
            draw(src,field,colors,stage,1,work/'contact-on.jpg',mask*(stage+1))
            pair=Image.new('RGB',(1920,519),(248,246,240))
            for index,state in enumerate(('off','on')):
                pic=Image.open(work/f'contact-{state}.jpg')
                pair.paste(pic.resize((958,519),Image.Resampling.LANCZOS),(962*index,0))
            pair.save(HERE/'contact-pair.jpg',quality=91,subsampling=0,optimize=True)
    # Keep both cuts and a state triplet available independently of the PDF.
    rows=[]
    for cut in (2,8):
        a=[np.loadtxt(work/f'cut-{cut}-{s}.csv',delimiter=',',skiprows=1) for s in range(3)]
        rows.append(np.column_stack([np.full(len(a[0]),cut),a[0][:,:2],*[v[:,k] for v in a for k in (2,3)]]))
    np.savetxt(HERE/'cuts.csv',np.concatenate(rows),delimiter=',',fmt='%.5f',
               header='z_m,x_m,bed_m,flow_y,flow_mask,cooling_y,cooling_mask,released_y,released_mask',comments='')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('work',type=Path,help='Empty temporary working directory')
    args=parser.parse_args()
    work=args.work.resolve();work.mkdir(exist_ok=True,parents=True);images(work)
