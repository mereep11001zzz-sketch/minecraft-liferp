"""Three distinct fixed-landform studies, in true metres (112 x 128).

This is a design-asset builder, not game terrain or physical simulation. Importing
this module does not initialize materials, run build_models.main, or export a
model. build(site) returns Mesh objects for the parent builder to export. Saved
v2 JSON records are the editable feature inputs; NPZ contains the resulting
surface for review and identical-state render comparisons.
"""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import PchipInterpolator
import build_models as bm

DOMAIN = (112, 128)
WATER_Y = 60.0
ORIGIN = [56.0, 60.0, 64.0]

# Named polygons and control points are deliberately different at each site.
# They are design proposals, not geological measurements or adopted values.
DESIGNS = {
 'estuary': {
  'title_ja': '低い非対称の河口 — 主水路・侵食岸・細粒棚・砂礫舌',
  'process_scope': 'fixed channel bed / banks / sediment bodies; no moving water or growth',
  'main_channel_xz': [[37,-4],[44,16],[40,34],[54,53],[58,75],[72,93],[65,111],[77,132]],
  'tributary_xz': [[5,94],[18,83],[24,66],[37,55],[48,51]],
  'inner_creek_xz': [[13,24],[21,34],[19,43],[30,52],[39,55]],
  'polygons': {
   'west-mud-shelf': [[2,17],[14,12],[29,18],[31,31],[25,43],[33,56],[23,72],[8,81],[0,63]],
   'inner-sand-tongue': [[25,12],[32,21],[34,32],[39,39],[46,37],[48,29],[43,19],[36,11]],
   'upper-gravel-pointbar': [[53,79],[56,85],[62,91],[67,92],[70,88],[65,80],[61,74]],
   'east-erosion-bank': [[65,54],[73,64],[77,77],[81,89],[79,98],[74,95],[69,85],[66,75],[60,65]],
   'dry-west-shoulder': [[0,86],[15,94],[22,112],[23,128],[0,128]],
  },
  'regions': [
   ['main-channel','Broadens toward the mouth; submerged thalweg and unequal banks.','REF-07 / REF-06'],
   ['west-mud-shelf','Low exposed fine sediment with branching channels, not a raised rock platform.','REF-07'],
   ['inner-sand-tongue','Convex depositional tongue; an opposite concave erosion bank remains distinct.','REF-07 / REF-06'],
   ['upper-gravel-pointbar','Coarser upper-channel deposit with a narrow tapered head.','REF-06'],
   ['east-erosion-bank','A steeper bank outside the bend; the cut changes the actual ground.','REF-06'],
   ['dry-west-shoulder','A low dry receiving shoulder tied to the whole floodplain.','REF-07'],
  ],
 },
 'coast': {
  'title_ja': '湾入する砂浜と層の岬 — 緩い被覆と硬い岩端を分ける',
  'process_scope': 'fixed beach / bedrock / rockfall blocks; no waves, tide animation, weather, or growth',
  'shoreline_xz': [[0,28],[16,35],[31,53],[46,65],[62,63],[75,50],[86,34],[96,20],[112,25]],
  'polygons': {
   'upper-headland': [[88,41],[98,37],[108,43],[112,54],[112,82],[101,87],[87,76],[82,63],[85,55]],
   'middle-bedding-ledge': [[83,31],[94,25],[103,29],[108,37],[109,47],[99,51],[90,49],[86,43],[78,43],[77,37]],
   'lower-wave-platform': [[77,27],[85,22],[95,18],[104,22],[107,29],[103,33],[93,31],[86,35],[77,34],[72,31]],
   'left-rock-nose': [[0,24],[10,28],[17,34],[19,43],[13,51],[4,54],[0,48]],
   'upper-soil-pocket': [[88,63],[91,60],[96,62],[98,66],[95,70],[90,69]],
   'back-beach-hollow': [[33,77],[43,73],[53,77],[60,86],[55,94],[43,92],[36,85]],
   'outer-stump': [[95,11],[99,9],[103,12],[104,16],[100,19],[96,17]],
  },
  'fractures': [
   {'name':'headland-open-joint','line_xz':[[94,43],[93,51],[95,60],[94,70]],'width_m':1.15,'depth_m':2.2},
   {'name':'middle-ledged-joint','line_xz':[[83,34],[89,38],[97,41],[105,43]],'width_m':.85,'depth_m':1.15},
  ],
  'talus': [
   {'name':'fallen-block-01','polygon':[[75,41],[78,40],[80,42],[79,45],[76,45]],'height_m':1.7},
   {'name':'fallen-block-02','polygon':[[80,29],[82,28],[84,30],[84,32],[81,33]],'height_m':1.15},
   {'name':'fallen-block-03','polygon':[[73,36],[75,35],[77,37],[76,39],[74,39]],'height_m':.8},
   {'name':'fallen-block-04','polygon':[[86,23],[88,22],[90,23],[90,25],[87,26]],'height_m':1.4},
   {'name':'fallen-block-05','polygon':[[14,27],[16,26],[18,28],[18,30],[15,30]],'height_m':1.0},
  ],
  'regions': [
   ['bay-beach','A concave gently rising sand beach; the shoreline is an elevation intersection, not a rectangle.','REF-08 / REF-11'],
   ['inland-low-divide','A rebuilt oblique low divide continues behind the beach, beside a receiving swale.','REF-08'],
   ['inland-receiving-swale','A real low ground connection from the back-beach hollow inland.','REF-08'],
   ['upper-headland','Thick inclined upper bed tied into inland ridge and broken by a true joint.','REF-02 / REF-04'],
   ['middle-bedding-ledge','A separately bounded lower bed with unequal run lengths and thickness.','REF-02 / REF-04'],
   ['lower-wave-platform','A low hard platform near still water with detached blocks and narrow sediment recesses.','REF-08'],
   ['left-rock-nose','A second smaller rock end closes the opposite side of the bay.','REF-08'],
   ['upper-soil-pocket','A recessed top retains soil without fading every rock boundary.','REF-03'],
   ['back-beach-hollow','A low receiving hollow behind the beach rather than a parallel painted stripe.','REF-08'],
   ['outer-stump','Separate rock remnant with real thickness, connected below the water reference.','REF-08'],
  ],
 },
 'volcano': {
  'title_ja': '古い固定ローブと冷却面 — 割れと灰のたまる低所',
  'process_scope': 'old solid surface only; no flowing lava, emission, thermal change, smoke, weather, or growth',
  'polygons': {
   'west-old-lobe': [[13,112],[24,124],[35,118],[43,104],[42,83],[54,69],[58,48],[51,35],[40,32],[31,44],[28,66],[16,84]],
   'east-old-lobe': [[46,98],[63,106],[76,94],[83,74],[85,61],[96,49],[95,34],[85,23],[73,25],[65,40],[62,59],[52,73]],
   'low-terminal-lobe': [[51,59],[64,65],[73,53],[77,33],[70,18],[61,12],[53,18],[48,34]],
   'west-rubble-toe': [[5,44],[16,49],[29,41],[38,29],[40,16],[31,8],[17,12],[8,26]],
   'central-ash-hollow': [[42,76],[49,78],[54,72],[54,61],[48,54],[40,59],[38,67]],
   'east-ash-basin': [[88,81],[99,85],[109,77],[109,62],[104,54],[95,56],[87,66]],
  },
  'fractures': [
   {'name':'west-cooling-rift','line_xz':[[30,111],[32,98],[30,88],[35,79],[36,69],[42,61],[43,49]],'width_m':1.4,'depth_m':1.1},
   {'name':'west-cross-joint','line_xz':[[18,91],[26,92],[32,90],[39,92]],'width_m':.8,'depth_m':.65},
   {'name':'east-cooling-rift','line_xz':[[63,96],[68,82],[69,68],[76,57],[77,43],[84,33]],'width_m':1.1,'depth_m':.9},
   {'name':'terminal-split','line_xz':[[60,46],[64,38],[61,29],[63,19]],'width_m':.9,'depth_m':.75},
   {'name':'short-east-cross-joint','line_xz':[[73,62],[80,65],[86,64]],'width_m':.75,'depth_m':.55},
  ],
  'regions': [
   ['older-substrate','Uneven fixed receiving ground; no repeated contour bands or moving fluid.','REF-09'],
   ['west-old-lobe','Long irregular cooled body with a broad crown and thick rounded terminal front.','REF-09'],
   ['east-old-lobe','A separate branch turning east, with different width, length and front.','REF-09'],
   ['low-terminal-lobe','Lower overlapping-generation toe, tapering south toward old substrate.','REF-09'],
   ['west-rubble-toe','Angular fragment field at an older front; large pieces affect the silhouette.','REF-09'],
   ['central-ash-hollow','Fine material held in a real low pocket between the solid bodies.','REF-09'],
   ['east-ash-basin','A broad collecting hollow; tuff is a native-material comparison, not an asserted ash simulation.','REF-09'],
  ],
 },
}


def smooth(a):
    a=np.clip(a,0.,1.)
    return a*a*(3.-2.*a)


def polygon_mask(x,z,poly):
    inside=np.zeros(np.broadcast(x,z).shape,bool)
    for (ax,az),(bx,bz) in zip(poly,poly[1:]+poly[:1]):
        inside^=((az>z)!=(bz>z)) & (x < (bx-ax)*(z-az)/((bz-az) or 1e-20)+ax)
    return inside


def segment_distance(x,z,line):
    d=np.full(np.broadcast(x,z).shape,np.inf)
    for (ax,az),(bx,bz) in zip(line,line[1:]):
        vx,vz=bx-ax,bz-az
        t=np.clip(((x-ax)*vx+(z-az)*vz)/(vx*vx+vz*vz),0,1)
        d=np.minimum(d,np.hypot(x-(ax+t*vx),z-(az+t*vz)))
    return d


def polygon_distance(x,z,poly):
    return segment_distance(x,z,poly+poly[:1])


def corner_grid(h):
    return np.stack([h[:-1,:-1],h[:-1,1:],h[1:,:-1],h[1:,1:]],-1)


def grid():
    z,x=np.mgrid[0:129,0:113].astype(float)
    zc,xc=np.mgrid[0:128,0:112].astype(float)
    return x,z,xc+.5,zc+.5


def set_region(c,m,r,xc,zc,name,poly,height,material,blend_m=0):
    mask=polygon_mask(xc,zc,poly)
    for k,(dx,dz) in enumerate([(0,0),(1,0),(0,1),(1,1)]):
        x,z=xc-.5+dx,zc-.5+dz
        y=height(x,z) if callable(height) else np.full_like(x,height)
        if blend_m:
            # Use a common vertex weight for adjacent cells: a smooth physical
            # receiving slope, not a texture opacity boundary.
            w=smooth(polygon_distance(x,z,poly)/blend_m)*polygon_mask(x,z,poly)
            c[:,:,k]=np.where(mask,c[:,:,k]*(1-w)+y*w,c[:,:,k])
        else:
            c[:,:,k]=np.where(mask,y,c[:,:,k])
    m[mask]=bm.M[material];r[mask]=name
    return mask


def estuary():
    d=DESIGNS['estuary'];x,z,xc,zc=grid()
    pts=np.array(d['main_channel_xz']);axis=PchipInterpolator(pts[:,1],pts[:,0],extrapolate=True)(z)
    dist=np.abs(x-axis)
    # Inland floodplain remains low, with a taller dry western shoulder.
    flood=60.45+.023*z+.003*x+2.1*np.exp(-((x-6)/18)**2)*smooth((z-60)/48)
    mouth_drop=2.2*(1-smooth(z/29))
    flood-=mouth_drop
    width=4.5+.048*(128-z)
    bankrun=np.where(x<axis,10.5,5.5)
    chmix=1-smooth((dist-width*.48)/(width*.62+bankrun))
    h=flood*(1-chmix)+(57.8+.002*z)*chmix
    # Two subordinate channels cut the low shelf; same Y=60 reference.
    for key,w,depth in [('tributary_xz',2.8,1.05),('inner_creek_xz',1.7,.65)]:
        dd=segment_distance(x,z,d[key]); influence=(1-smooth(dd/(w*2.1)))
        bed=59.35-depth*.25+.006*z
        h=np.minimum(h,h*(1-influence)+bed*influence)
    c=corner_grid(h);m=np.full((128,112),bm.M['mud']);r=np.full((128,112),'low-floodplain',dtype='<U64')
    axis_c=PchipInterpolator(pts[:,1],pts[:,0])(zc)
    channel=np.abs(xc-axis_c)<(4.5+.048*(128-zc))*1.1
    r[channel]='main-channel';m[channel]=bm.M['gravel']
    dry=(c.mean(-1)>62.4);m[dry]=bm.M['coarse_dirt']
    m[(c.mean(-1)>63.25)&(xc<31)]=bm.M['grass_block_top']
    # Physical low deposits. Broad side blending makes them deposition bodies,
    # while the outside erosion bank below is explicitly cut and steeper.
    p=d['polygons']
    set_region(c,m,r,xc,zc,'west-mud-shelf',p['west-mud-shelf'],lambda x,z:60.14+.006*z+.07*np.maximum(0,(22-x)/22),'mud',3)
    set_region(c,m,r,xc,zc,'inner-sand-tongue',p['inner-sand-tongue'],lambda x,z:60.18+.031*z-.016*np.abs(x-38),'sand',3)
    set_region(c,m,r,xc,zc,'upper-gravel-pointbar',p['upper-gravel-pointbar'],lambda x,z:60.85+.01*(z-75)-.02*np.abs(x-61),'gravel',2)
    set_region(c,m,r,xc,zc,'east-erosion-bank',p['east-erosion-bank'],lambda x,z:62.15+.009*z+.022*(x-67),'dirt',0)
    r[polygon_mask(xc,zc,p['dry-west-shoulder'])]='dry-west-shoulder'
    # Restore thin channel incisions through the deposited mudflat. This is an
    # actual lower top face rather than blue paint or a superposed plane.
    for key,w in [('tributary_xz',1.65),('inner_creek_xz',1.0)]:
        mask=segment_distance(xc,zc,d[key])<w
        for k,(dx,dz) in enumerate([(0,0),(1,0),(0,1),(1,1)]):
            c[:,:,k]=np.where(mask,np.minimum(c[:,:,k],59.15+.004*(zc-.5+dz)),c[:,:,k])
        m[mask]=bm.M['mud'];r[mask]=key.replace('_xz','')
    return c,m,r


def coast():
    d=DESIGNS['coast'];x,z,xc,zc=grid();shore=np.array(d['shoreline_xz'])
    shorez=PchipInterpolator(shore[:,0],shore[:,1])(x)
    inland=z-shorez
    # The beach curves into the bay. Its width and rise change locally rather
    # than creating parallel equal-height contour strips.
    h=60+.092*inland+.105*np.maximum(inland-17,0)
    h+=2.8*np.exp(-((x-92)/27)**2)*smooth((z-67)/42)
    # Inland shoulder is rebuilt as a low oblique divide and an unequal
    # receiving swale; the far landscape is not a retained flat slab.
    h+=4.3*np.exp(-((x-(22+.18*z))/17)**2)*smooth((inland-22)/45)
    h-=1.9*np.exp(-((x-60)/12)**2)*smooth((inland-20)/42)
    h+=2.1*np.exp(-((x-105)/19)**2-((z-104)/26)**2)
    h-=.9*np.exp(-((x-47)/13)**2-((z-85)/12)**2)
    c=corner_grid(h);m=np.full((128,112),bm.M['sand']);r=np.full((128,112),'bay-beach',dtype='<U64')
    dc=zc-PchipInterpolator(shore[:,0],shore[:,1])(xc)
    dry_edge=23+3*smooth((xc-18)/22)-5*np.exp(-((xc-58)/12)**2)
    m[dc>dry_edge]=bm.M['grass_block_top'];r[dc>dry_edge]='inland-receiving-slope'
    # Bare soil collects at the swale, the rock contacts, and the small left
    # shoulder. It is not an equal-width stripe along the entire beach.
    bare=(dc>dry_edge-1)&(dc<dry_edge+5)&((np.abs(xc-58)<9)|(xc<24)|(xc>78))
    m[bare]=bm.M['coarse_dirt']
    r[(dc>38)&(np.abs(xc-(22+.18*zc))<15)]='inland-low-divide'
    r[(dc>24)&(np.abs(xc-60)<10)]='inland-receiving-swale'
    p=d['polygons']
    # Lower bed before upper bed: footprints overlap by design, but only one
    # final ground surface survives. There are no hidden copied terrain tops.
    set_region(c,m,r,xc,zc,'lower-wave-platform',p['lower-wave-platform'],lambda x,z:60.8+.025*(z-22)+.008*(x-90),'stone')
    set_region(c,m,r,xc,zc,'middle-bedding-ledge',p['middle-bedding-ledge'],lambda x,z:65.0+.072*(z-33)+.032*(x-93),'andesite')
    set_region(c,m,r,xc,zc,'upper-headland',p['upper-headland'],lambda x,z:72.5+.065*(z-53)-.045*np.abs(x-98)+1.4*np.maximum(0,1-np.abs(x-98)/11)*np.maximum(0,1-np.abs(z-64)/17),'stone')
    set_region(c,m,r,xc,zc,'left-rock-nose',p['left-rock-nose'],lambda x,z:64.1+.09*(z-30)-.055*x,'andesite')
    set_region(c,m,r,xc,zc,'outer-stump',p['outer-stump'],lambda x,z:62.35+.11*(z-12)-.09*np.abs(x-100),'stone')
    # Recess is made by lowering the same rock top, then changing its material.
    mask=polygon_mask(xc,zc,p['upper-soil-pocket'])
    c[mask]-=.625;m[mask]=bm.M['dirt'];r[mask]='upper-soil-pocket'
    set_region(c,m,r,xc,zc,'back-beach-hollow',p['back-beach-hollow'],lambda x,z:62.5+.022*(z-80)+.014*np.abs(x-47),'coarse_dirt',4)
    for f in d['fractures']:
        mask=(segment_distance(xc,zc,f['line_xz'])<f['width_m']/2)&np.isin(m,[bm.M['stone'],bm.M['andesite']])
        c[mask]-=f['depth_m'];r[mask]=f['name']
    # Embedded angular fallen blocks replace their receiving top cells.
    # Their maximum thicknesses vary and their footprints are all different.
    for j,t in enumerate(d['talus']):
        poly=t['polygon'];mask=polygon_mask(xc,zc,poly);cent=np.mean(poly,axis=0)
        for k,(dx,dz) in enumerate([(0,0),(1,0),(0,1),(1,1)]):
            delta=t['height_m']-.12*np.abs(xc-.5+dx-cent[0])-.09*np.abs(zc-.5+dz-cent[1])
            c[:,:,k]=np.where(mask,c[:,:,k]+np.maximum(.25,delta),c[:,:,k])
        m[mask]=bm.M['andesite'];r[mask]=t['name']
    # Coarse deposits are localized at the cliff toe rather than recoloring
    # the entire beach. Small grains remain native texture, not tiny cubes.
    toe=(xc>70)&(xc<88)&(zc>32)&(zc<54)&(m==bm.M['sand'])
    m[toe]=bm.M['gravel'];r[toe]='cliff-toe-coarse-deposit'
    return c,m,r


def volcano():
    d=DESIGNS['volcano'];x,z,xc,zc=grid();p=d['polygons']
    h=62.1+.043*z+.022*x
    h+=1.35*np.exp(-((x-12)/18)**2-((z-105)/32)**2)
    h-=.9*np.exp(-((x-94)/16)**2-((z-67)/19)**2)
    c=corner_grid(h);m=np.full((128,112),bm.M['basalt_top']);r=np.full((128,112),'older-substrate',dtype='<U64')
    # Separate frozen bodies with unequal crown widths and thick toe fronts.
    # Shape is determined in metres, not by changing the colour of one field.
    lobes=[('west-old-lobe',5.2,4.8,31,82,19,51),('east-old-lobe',4.15,3.6,72,63,22,44),('low-terminal-lobe',3.35,3.0,61,35,15,29)]
    for name,lift,rounding,cx,cz,rx,rz in lobes:
        poly=p[name];mask=polygon_mask(xc,zc,poly)
        for k,(dx,dz) in enumerate([(0,0),(1,0),(0,1),(1,1)]):
            xx,zz=xc-.5+dx,zc-.5+dz
            depth=polygon_distance(xx,zz,poly)
            crown=np.maximum(.25,1-.24*np.abs(xx-cx)/rx-.14*np.abs(zz-cz)/rz)
            raised=lift*smooth(depth/rounding)*crown
            # A retained terminal lip gives real thickness, while the upper
            # crown bends in broad planes and is not a huge horizontal slab.
            raised+=.65*smooth(depth/1.1)
            c[:,:,k]=np.where(mask,np.maximum(c[:,:,k],62.1+.043*zz+.022*xx+raised),c[:,:,k])
        m[mask]=bm.M['basalt_top'];r[mask]=name
    # Angular old rubbly front, not active aa flow. Individual blocks occur at
    # unequal places and sizes; small rubble remains the existing gravel tile.
    rubble=polygon_mask(xc,zc,p['west-rubble-toe'])
    m[rubble]=bm.M['gravel'];r[rubble]='west-rubble-toe'
    blocks=[(12,32,4,6,1.0),(22,24,6,4,1.3),(31,31,3,7,.85),(27,16,5,3,.7),(16,19,3,4,.65),(31,40,4,3,.9)]
    for n,(cx,cz,rx,rz,hh) in enumerate(blocks):
        mask=((np.abs(xc-cx)/rx+np.abs(zc-cz)/rz)<1)&rubble
        for k,(dx,dz) in enumerate([(0,0),(1,0),(0,1),(1,1)]):
            add=np.maximum(.2,hh-.08*np.abs(xc-.5+dx-cx)-.055*np.abs(zc-.5+dz-cz))
            c[:,:,k]=np.where(mask,c[:,:,k]+add,c[:,:,k])
        m[mask]=bm.M['basalt_side'];r[mask]='old-angular-rubble-'+str(n+1)
    for name in ['central-ash-hollow','east-ash-basin']:
        poly=p[name];mask=polygon_mask(xc,zc,poly)
        for k,(dx,dz) in enumerate([(0,0),(1,0),(0,1),(1,1)]):
            xx,zz=xc-.5+dx,zc-.5+dz
            base=62.1+.043*zz+.022*xx
            dep=(.75 if name=='central-ash-hollow' else .5)*smooth(polygon_distance(xx,zz,poly)/3)
            c[:,:,k]=np.where(mask,base-dep,c[:,:,k])
        m[mask]=bm.M['tuff'];r[mask]=name
    for f in d['fractures']:
        mask=(segment_distance(xc,zc,f['line_xz'])<f['width_m']/2)&(m==bm.M['basalt_top'])
        c[mask]-=f['depth_m'];r[mask]=f['name'];m[mask]=bm.M['basalt_side']
    return c,m,r


def surface_meshes(site,c,m,r,base=48.):
    """One top per cell and each real discontinuity exactly once.

    Named region meshes remain separately editable. The absence of a duplicated
    covered base skin is deliberate; this is the actual rebuilt terrain surface.
    """
    groups={}
    def group(name,role):
        if name not in groups:groups[name]=bm.Mesh(site+'--'+name,role)
        return groups[name]
    for z in range(128):
      for x in range(112):
        q=c[z,x];tx=int(m[z,x]);name=str(r[z,x]);top=group(name+'--top--'+bm.NAMES[tx],'rebuilt fixed surface; named physical region')
        p=[[x,q[0],z],[x+1,q[1],z],[x,q[2],z+1],[x+1,q[3],z+1]]
        top.face([p[0],p[2],p[3]],tx);top.face([p[0],p[3],p[1]],tx)
        walltx=bm.M['dirt'] if tx in [bm.M['grass_block_top'],bm.M['dirt_path_top'],bm.M['coarse_dirt']] else bm.M['basalt_side'] if tx==bm.M['basalt_top'] else tx
        wall=group(name+'--thickness--'+bm.NAMES[walltx],'exposed physical thickness or open fracture; single owner')
        if x<111:
          b=c[z,x+1];aa=np.array([q[1],q[3]]);bb=np.array([b[0],b[2]])
          if np.max(np.abs(aa-bb))>1e-8:
            wtx=walltx if aa.mean()>bb.mean() else int(m[z,x+1])
            a=[[x+1,aa[0],z],[x+1,aa[1],z+1],[x+1,bb[1],z+1],[x+1,bb[0],z]]
            wall.face(a[:3],wtx);wall.face([a[0],a[2],a[3]],wtx)
        if z<127:
          b=c[z+1,x];aa=np.array([q[2],q[3]]);bb=np.array([b[0],b[1]])
          if np.max(np.abs(aa-bb))>1e-8:
            wtx=walltx if aa.mean()>bb.mean() else int(m[z+1,x])
            a=[[x,aa[0],z+1],[x,bb[0],z+1],[x+1,bb[1],z+1],[x+1,aa[1],z+1]]
            wall.face(a[:3],wtx);wall.face([a[0],a[2],a[3]],wtx)
        if x==0:wall.face([[x,base,z],[x,base,z+1],p[2],p[0]],walltx)
        if x==111:wall.face([p[1],p[3],[x+1,base,z+1],[x+1,base,z]],walltx)
        if z==0:wall.face([p[0],p[1],[x+1,base,z],[x,base,z]],walltx)
        if z==127:wall.face([[x,base,z+1],[x+1,base,z+1],p[3],p[2]],walltx)
    return [b for b in groups.values() if b.f]


def build(site):
    """Return named Mesh bodies; root owns export, UV QA, native tiles and render."""
    if site not in DESIGNS:raise ValueError('site must be estuary, coast or volcano')
    c,m,r={'estuary':estuary,'coast':coast,'volcano':volcano}[site]()
    if c.shape!=(128,112,4) or not np.isfinite(c).all():raise ValueError('invalid surface')
    bodies=surface_meshes(site,c,m,r)
    if any(not np.isfinite(np.array(b.v)).all() for b in bodies):raise ValueError('nonfinite vertex')
    out=bm.OUT/'models';out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/(site+'-v2-surface.npz'),corners=c,material=m,region=r)
    metadata={
     'version':bm.VERSION, 'site':site, 'world_domain_m':[112,128],
     'world_origin_m':ORIGIN,'still_water_reference_y_m':WATER_Y,'pixels_per_m':16,
     'status':'design candidate; Minecraft / collision performance / adoption not tested',
     'source_design':DESIGNS[site],
     'material_policy':'Native Minecraft tiles at 16 px/m; no resolution increase; tiny grains are texture.',
     'geometry_rule':'One rebuilt surface; layer thickness / open cracks / support are geometry. No stacked duplicate ground skin.',
     'scope_exclusions':['moving water','weather','flowing lava','plant growth'],
     'bounds_y_m':[float(c.min()),float(c.max())],
     'regions_cells':{str(k):int((r==k).sum()) for k in np.unique(r)},
     'mesh_groups':[b.name for b in bodies],
     'validation':{'finite_corners':bool(np.isfinite(c).all()),'surface_cells':14336,'named_groups':len(bodies),'faces':sum(len(b.f) for b in bodies)},
    }
    bm.save(out/(site+'-v2-design.json'),metadata)
    return bodies
