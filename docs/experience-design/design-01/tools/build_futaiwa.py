"""Whole-basin shape revision with immutable adopted contacts.

Design assets only. The caller retains ownership of material initialization,
export, camera matching and collision/runtime acceptance. This module replaces
new_futaiwa(b, protected, rd), returning the same (corners, material, regions).
No phase 02 or implementation work is performed.
"""
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import distance_transform_edt
import build_models as bm

# Explicit, nonperiodic landform inputs. Coordinates and elevations are proposal
# data, not geographic measurements. Adjacent accepted cells always win.
INPUTS = {
 'transition_width_m':9.0,
 'free_displacement_limit_m':16.0,
 'valley_z_x':[[0,59],[24,61],[45,64],[66,63],[88,68],[108,66],[128,66]],
 'valley_z_y':[[0,72.0],[22,70.0],[44,67.5],[66,65.8],[89,64.4],[109,63.4],[128,62.7]],
 'west_crest_z_x':[[0,19],[26,24],[52,28],[79,22],[105,31],[128,37]],
 'west_crest_z_y':[[0,86],[26,84.8],[52,81.0],[79,77.5],[105,74],[128,72]],
 'east_crest_z_x':[[0,104],[28,99],[49,97],[71,102],[94,98],[112,94],[128,91]],
 'east_crest_z_y':[[0,93],[28,94],[49,90],[71,86],[94,81.5],[112,77.2],[128,73.0]],
 'spurs':[
  {'name':'northeast-buttress-shoulder','line_xz':[[102,24],[94,36],[85,45],[77,50]],'half_width_m':11.0,'lift_m':2.1},
  {'name':'southeast-rounded-shoulder','line_xz':[[107,71],[98,71],[89,77],[77,88]],'half_width_m':13.0,'lift_m':2.65},
  {'name':'west-dividing-shoulder','line_xz':[[24,43],[34,48],[42,59],[48,66]],'half_width_m':10.5,'lift_m':1.55},
 ],
 'hollows':[
  {'name':'east-soil-receiving-hollow','line_xz':[[96,51],[87,58],[80,67],[72,73]],'half_width_m':8.0,'cut_m':1.75,
   'polygon':[[91,47],[99,50],[93,59],[84,68],[73,76],[70,71],[77,61],[85,54]]},
  {'name':'west-soil-hollow','line_xz':[[29,69],[39,75],[49,79]],'half_width_m':10.0,'cut_m':1.55,
   'polygon':[[25,65],[35,66],[44,71],[51,77],[49,83],[40,88],[30,82],[24,73]]},
  {'name':'north-saddle','line_xz':[[53,16],[57,24],[62,29]],'half_width_m':8.0,'cut_m':1.15,
   'polygon':[[47,15],[54,11],[60,17],[65,26],[61,31],[54,28]]},
 ],
 'rock_bodies':[
  {'name':'east-crown-break','polygon':[[96,24],[104,26],[106,33],[101,39],[95,37],[91,32]],
   'plane':[92.8,.13,-.065,99,30],'max_rise_m':1.65,'edge_run_m':1.1,'material':'stone',
   'reason':'Crest break with a diagonal upper edge, a short toe and one oblique joint.'},
  {'name':'east-upper-buttress','polygon':[[84,37],[92,34],[100,40],[98,47],[91,53],[83,51],[78,46],[80,40]],
   'plane':[85.7,.43,-.15,88,43],'max_rise_m':2.2,'edge_run_m':1.15,'material':'stone',
   'reason':'A broad but finite dipping rock body wraps the north shoulder; its lower edge is not parallel to the crown.'},
  {'name':'east-middle-projecting-bed','polygon':[[79,54],[85,51],[93,55],[95,59],[90,64],[84,65],[78,62],[77,58]],
   'plane':[79.2,.49,-.035,82,58],'max_rise_m':2.35,'edge_run_m':.85,'material':'stone',
   'reason':'Joined bed for the retained local projection X77.25..78/Z59..61; thickness is geometry.'},
  {'name':'east-lower-rock-toe','polygon':[[76,68],[83,67],[87,72],[84,77],[78,79],[73,75],[72,71]],
   'plane':[74.8,.27,-.13,78,72],'max_rise_m':1.4,'edge_run_m':1.0,'material':'andesite',
   'reason':'Shorter lower rock toe broken across the drainage direction; receives fallen fragments below.'},
  {'name':'west-rock-nose','polygon':[[43,58],[47,60],[49,66],[46,70],[41,69],[38,64],[39,60]],
   'plane':[75.0,-.17,-.10,43,63],'max_rise_m':1.25,'edge_run_m':1.0,'material':'andesite',
   'reason':'Small opposing nose at the west shoulder, not a copied east cliff.'},
 ],
 'fractures':[
  {'name':'crown-oblique-open-joint','body':'east-crown-break','line_xz':[[95,28],[98,31],[100,35]],'width_m':.95,'depth_m':.75},
  {'name':'upper-buttress-joint','body':'east-upper-buttress','line_xz':[[88,37],[89,42],[92,46],[92,50]],'width_m':1.05,'depth_m':.85},
  {'name':'middle-bed-cross-joint','body':'east-middle-projecting-bed','line_xz':[[81,54],[83,58],[88,61],[92,61]],'width_m':.85,'depth_m':.625},
  {'name':'toe-open-joint','body':'east-lower-rock-toe','line_xz':[[75,71],[79,72],[82,75]],'width_m':.8,'depth_m':.45},
 ],
 'soil_pockets':[
  {'name':'upper-pocket','polygon':[[92,44],[95,44],[96,47],[93,49],[91,47]],'recess_m':.375},
  {'name':'middle-pocket','polygon':[[86,56],[89,55],[91,57],[89,59],[86,59]],'recess_m':.3125},
 ],
 'mantle_regions':[
  {'name':'east-eroded-mantle','polygon':[[78,25],[91,24],[97,34],[92,44],[96,54],[89,63],[85,76],[77,84],[69,77],[71,65],[75,57],[71,44]],'material':'coarse_dirt'},
  {'name':'west-shoulder-bare-ground','polygon':[[34,47],[43,50],[48,58],[48,66],[43,72],[36,68],[33,60]],'material':'coarse_dirt'},
  {'name':'east-toe-fragment-apron','polygon':[[72,65],[79,66],[82,72],[77,80],[70,82],[68,77],[69,70]],'material':'gravel'},
 ],
 'extra_geometry':{
  'projecting_shelf_xz_m':[77.25,59,78.0,61],
  'projection_m':.75,'thickness_m':.50,
  'existing_talus_xz_m':[[74.2,63.4],[73.1,64.6],[75.5,64.8],[72.4,65.6],[74.8,66.1]],
  'placement_rule':'Keep existing shelf_and_talus(c). Heights conform to this returned surface; XZ, widths, projection and thickness stay as the saved comparison candidate.',
  'adoption':'comparison candidate only; these are not adopted walking-route changes',
 },
}


def smooth(v):
    v=np.clip(v,0,1)
    return v*v*(3-2*v)


def curve(points,z):
    a=np.array(points,float)
    return PchipInterpolator(a[:,0],a[:,1],extrapolate=True)(z)


def line_distance(x,z,line):
    d=np.full(np.broadcast(x,z).shape,np.inf)
    for (ax,az),(bx,bz) in zip(line,line[1:]):
        vx,vz=bx-ax,bz-az;t=np.clip(((x-ax)*vx+(z-az)*vz)/(vx*vx+vz*vz),0,1)
        d=np.minimum(d,np.hypot(x-ax-t*vx,z-az-t*vz))
    return d


def inside(x,z,p):
    b=np.zeros(np.broadcast(x,z).shape,bool)
    for (ax,az),(bx,bz) in zip(p,p[1:]+p[:1]):
        b^=((az>z)!=(bz>z))&(x<(bx-ax)*(z-az)/((bz-az) or 1e-20)+ax)
    return b


def polygon_weight(x,z,p,width):
    return inside(x,z,p)*smooth(line_distance(x,z,p+p[:1])/width)


def corners(h):
    return np.stack([h[:-1,:-1],h[:-1,1:],h[1:,:-1],h[1:,1:]],-1)


def new_futaiwa(b,protected,rd):
    """Rebuild the whole free basin, then restore every accepted corner exactly."""
    z,x=np.mgrid[:129,:113].astype(float);zc,xc=np.mgrid[:128,:112].astype(float);zc+=.5;xc+=.5
    vp=np.zeros((129,113),bool)
    for dz,dx in [(0,0),(0,1),(1,0),(1,1)]:vp[dz:128+dz,dx:112+dx]|=protected
    dist=distance_transform_edt(~vp);w=smooth(dist/INPUTS['transition_width_m'])
    axis=curve(INPUTS['valley_z_x'],z);base=curve(INPUTS['valley_z_y'],z)
    wx=curve(INPUTS['west_crest_z_x'],z);wy=curve(INPUTS['west_crest_z_y'],z)
    ex=curve(INPUTS['east_crest_z_x'],z);ey=curve(INPUTS['east_crest_z_y'],z)
    # Different broad cross sections on the two sides. No periodic ridges,
    # random height noise, equal-height stairs, or retained giant slope plane.
    wt=np.clip((axis-x)/np.maximum(axis-wx,1),0,1)
    et=np.clip((x-axis)/np.maximum(ex-axis,1),0,1)
    west=base+(wy-base)*(1-(1-wt)**1.58)
    east=base+(ey-base)*smooth(et)
    west-=.095*np.maximum(wx-x,0)
    east-=.14*np.maximum(x-ex,0)
    macro=np.where(x<axis,west,east)
    for q in INPUTS['spurs']:
        d=line_distance(x,z,q['line_xz']);macro+=q['lift_m']*(1-smooth(d/q['half_width_m']))
    for q in INPUTS['hollows']:
        d=line_distance(x,z,q['line_xz']);macro-=q['cut_m']*(1-smooth(d/q['half_width_m']))
    # The enlarged limit acts only in the free field. All adjacent vertices of
    # adopted cells have w=0, including protected C/J/route/dry work contacts.
    offset=np.clip(macro-b['ground'],-INPUTS['free_displacement_limit_m'],INPUTS['free_displacement_limit_m'])
    field=b['ground']+offset*w
    material=np.full((128,112),bm.M['grass_block_top']);regions=[]
    # Materials follow receiving / eroding / exposed physical regions; there is
    # no global slope threshold generating repeating rock/soil sawtooth bands.
    for q in INPUTS['mantle_regions']:
        mask=inside(xc,zc,q['polygon'])&~protected;material[mask]=bm.M[q['material']]
        regions.append({'name':q['name'],'polygon_m':q['polygon'],'kind':'material-bearing landform region','cells':int(mask.sum()),'reference':'REF-03 / REF-04'})
    for q in INPUTS['hollows']:
        mask=inside(xc,zc,q['polygon'])&~protected;material[mask]=bm.M['dirt']
        regions.append({'name':q['name'],'polygon_m':q['polygon'],'line_xz_m':q['line_xz'],'kind':'cut receiving hollow','cut_design_m':q['cut_m'],'cells':int(mask.sum()),'reference':'REF-03 / REF-04'})
    body_by_name={q['name']:q for q in INPUTS['rock_bodies']}
    for q in INPUTS['rock_bodies']:
        p=q['polygon'];weight=polygon_weight(x,z,p,q['edge_run_m'])*w
        h,sx,sz,ox,oz=q['plane'];bed=h+sx*(x-ox)+sz*(z-oz)
        # The shoulder and buried rear connect through a finite physical run.
        # The broad bed changes orientation, while its exposed rim is thick.
        delta=np.clip(bed-field,-.75,q['max_rise_m'])
        field+=delta*weight
        mask=inside(xc,zc,p)&~protected;material[mask]=bm.M[q['material']]
        regions.append({'name':q['name'],'polygon_m':p,'plane_y_sx_sz_origin':q['plane'],'edge_run_m':q['edge_run_m'],'max_rise_m':q['max_rise_m'],'rock_cells':int(mask.sum()),'reason':q['reason'],'reference':'REF-02 / REF-04'})
    for q in INPUTS['fractures']:
        body=body_by_name[q['body']];maskv=inside(x,z,body['polygon']);dd=line_distance(x,z,q['line_xz'])
        # V-shaped physical opening, not a painted dark strip or floating skin.
        cut=(1-smooth(dd/(q['width_m']*.5+.35)))*q['depth_m']*maskv*w
        field-=cut
        regions.append({'name':q['name'],'line_xz_m':q['line_xz'],'width_design_m':q['width_m'],'depth_design_m':q['depth_m'],'max_actual_vertex_cut_m':float(cut.max()),'kind':'physical recessed fracture','reference':'REF-04'})
    for q in INPUTS['soil_pockets']:
        weight=polygon_weight(x,z,q['polygon'],.55)*w;field-=q['recess_m']*weight
        mask=inside(xc,zc,q['polygon'])&~protected;material[mask]=bm.M['dirt']
        regions.append({'name':q['name'],'polygon_m':q['polygon'],'kind':'soil-bearing recess in the rock top','surface_recess_m':q['recess_m'],'soil_cells':int(mask.sum()),'reference':'REF-03 / REF-04'})
    c=corners(field)
    # Protected cells are restored after every operation; never approximated.
    c[protected]=b['corners'][protected]
    oldmap=np.array([bm.M['dirt'],bm.M['grass_block_top'],bm.M['dirt_path_top'],bm.M['coarse_dirt'],bm.M['gravel'],bm.M['stone'],bm.M['mud'],bm.M['grass_block_top']])
    material[rd<1.05]=bm.M['dirt_path_top']
    material[protected]=oldmap[b['material'][protected]]
    assert np.isfinite(c).all() and np.array_equal(c[protected],b['corners'][protected])
    regions.insert(0,{'name':'whole-basin-topology-v2','kind':'rebuilt free shoulder / ridge / valley field','inputs':INPUTS,'protected_cells':int(protected.sum()),'free_cells':int((~protected).sum()),'protected_corner_max_change_m':0.0,'free_corner_max_change_m':float(np.max(np.abs(c-b['corners'])[~protected])),'transition':'Cubic zero-slope weight across 9m from every protected vertex. Protected corners restored exactly last. Existing protected discontinuities remain historical constraints.','material_rule':'named process/landform regions; no global slope thresholds','reference':'REF-02 / REF-03 / REF-04'})
    return c,material,regions

# Both spellings are supported for a minimal parent integration.
futaiwa_new=new_futaiwa


def _point_in_polygon(x,z,poly):
    result=False
    for (ax,az),(bx,bz) in zip(poly,poly[1:]+poly[:1]):
        if (az>z)!=(bz>z) and x<(bx-ax)*(z-az)/(bz-az)+ax:result=not result
    return result


def _split_convex(poly,a,b):
    """Split a convex horizontal polygon by a line, retaining both halves."""
    ax,az=a;vx,vz=b[0]-ax,b[1]-az
    side=[vx*(z-az)-vz*(x-ax) for x,z in poly]
    if min(side)>=-1e-10 or max(side)<=1e-10:return [poly]
    halves=[]
    for sign in (1,-1):
        out=[]
        for i,p in enumerate(poly):
            q=poly[(i+1)%len(poly)];sp=sign*side[i];sq=sign*side[(i+1)%len(poly)]
            if sp>=-1e-10:out.append(p)
            if (sp>1e-10 and sq<-1e-10) or (sp<-1e-10 and sq>1e-10):
                t=sp/(sp-sq);out.append((p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])))
        cleaned=[]
        for p in out:
            if not cleaned or abs(p[0]-cleaned[-1][0])+abs(p[1]-cleaned[-1][1])>1e-9:cleaned.append(p)
        if len(cleaned)>2 and abs(cleaned[0][0]-cleaned[-1][0])+abs(cleaned[0][1]-cleaned[-1][1])<1e-9:cleaned.pop()
        if len(cleaned)>2:halves.append(cleaned)
    return halves


def build_bodies(c,material,protected,base=None):
    """Top faces split at physical-region polygons without changing their planes.

    This optional replacement for bm.terrain_bodies removes the 1m stair-step
    material silhouette. Every resulting face is a subset of one original
    triangle: it adds no raised skin and does not move accepted supports. The
    caller still appends bm.shelf_and_talus(c), whose XZ positions are retained.
    """
    features=[]
    for q in INPUTS['mantle_regions']:features.append((q['name'],q['polygon'],bm.M[q['material']]))
    for q in INPUTS['hollows']:features.append((q['name'],q['polygon'],bm.M['dirt']))
    for q in INPUTS['rock_bodies']:features.append((q['name'],q['polygon'],bm.M[q['material']]))
    for q in INPUTS['soil_pockets']:features.append((q['name'],q['polygon'],bm.M['dirt']))
    lines={}
    for name,poly,tx in features:
      for a,b in zip(poly,poly[1:]+poly[:1]):
       for z in range(max(0,int(np.floor(min(a[1],b[1])))),min(128,int(np.floor(max(a[1],b[1])))+1)):
        for x in range(max(0,int(np.floor(min(a[0],b[0])))),min(112,int(np.floor(max(a[0],b[0])))+1)):
         lines.setdefault((z,x),[]).append((a,b))
    groups={}
    def target(name,tx):
        key=name+'--'+bm.NAMES[tx]
        if key not in groups:groups[key]=bm.Mesh('futaiwa--'+key,'original ground planes partitioned at named physical material boundary; no raised overlay')
        return groups[key]
    def classify(x,z):
        name,tx='rebuilt-mantle',bm.M['grass_block_top']
        for n,p,t in features:
            if _point_in_polygon(x,z,p):name,tx=n,t
        return name,tx
    for z in range(128):
      for x in range(112):
        q=c[z,x];verts=[(x,z),(x+1,z),(x,z+1),(x+1,z+1)]
        forced=protected[z,x] or int(material[z,x])==bm.M['dirt_path_top']
        for ids in [(0,2,3),(0,3,1)]:
            tri=[verts[i] for i in ids];polys=[tri]
            if not forced:
                for a,b in lines.get((z,x),[]):polys=[part for poly in polys for part in _split_convex(poly,a,b)]
            # Cell triangles are nondegenerate and have integer XZ vertices.
            eq=np.array([[u,v,1] for u,v in tri]);coef=np.linalg.solve(eq,np.array([q[i] for i in ids]))
            for poly in polys:
                cx=sum(a[0] for a in poly)/len(poly);cz=sum(a[1] for a in poly)/len(poly)
                if forced:name,tx=('retained-contact' if protected[z,x] else 'path-continuation'),int(material[z,x])
                else:name,tx=classify(cx,cz)
                mesh=target(name,tx);p=[[xx,float(coef[0]*xx+coef[1]*zz+coef[2]),zz] for xx,zz in poly]
                # Triangulation stays on the identical physical plane.
                for j in range(1,len(p)-1):mesh.face([p[0],p[j],p[j+1]],tx)
    # Reuse the parent's physical exposed-side construction and the exact shelf
    # opening. Top groups are replaced, so no contact skin is duplicated.
    sides=bm.terrain_bodies('futaiwa',c,material,protected,base=float(c.min())-1 if base is None else base)
    sides=[b for b in sides if 'exposed-sides--' in b.name]
    return list(groups.values())+sides
