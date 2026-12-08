"""Edit surface classes on the archived 1/16-m grid. No mesh edits."""
import numpy as np
from scipy.ndimage import distance_transform_edt, gaussian_filter, map_coordinates

def palette():
    from raster import PALETTE
    c = PALETTE.copy()
    c[53] = [121,103,73]
    c[234:238] = [[142,139,87],[134,143,81],[113,128,87],[129,117,86]]
    return c

def world_fields(basin, edge, forest, plants, sites):
    z,x = np.indices(edge.shape)
    cx,cz = x//16,z//16
    base = basin['material'][cz,cx]
    route = basin['path_distance'][cz,cx]
    wet = basin['moisture'][cz,cx]
    sun = basin['sun'][cz,cx]
    role_lut = np.array([0,2,3,7,1,7,3,5,1,3,7,3,53,53,3,0])
    archived = base.copy()
    allowed = np.isin(base,[1,2,3,5,7]) & (basin['slope'][cz,cx]<1.88)
    assign = allowed & (edge>0)
    archived[assign] = role_lut[edge[assign]]
    tile = forest['tiles'][(cx//64)+(cz//64)*2,cz%64,cx%64]
    # Same nibble address as floor7.edge7 in the archived shader.
    gx,gz = x//4,z//4
    packed = forest['cover'][gz//64,gz%64,gx//8,(gx%8)//2]
    local_cover = ((packed >> (4*(gx%2))) & 15)/15
    forest_weight = tile[:,:,:2].max(axis=2)/255 * local_cover
    forest_weight *= (tile[:,:,3]>252) & np.isin(base,[1,3,6,7]) & ~np.isin(edge,[1,2,3,4,7,9,10,11,12])
    # Reuse measured plant roots to connect existing C tufts to ground cover.
    roots = np.zeros(edge.shape,dtype=bool)
    for plant in plants['grass']:
        ix,iz = np.floor(plant[:2]*16).astype(int)
        roots[iz,ix] = True
    root_dist = distance_transform_edt(~roots)/16
    stone = archived==5
    to_stone = distance_transform_edt(~stone)/16
    grass = np.isin(archived,[1,7])
    to_grass = distance_transform_edt(~grass)/16
    to_soil = distance_transform_edt(~np.isin(archived,[2,3,53]))/16
    rng = np.random.default_rng(9102)
    coarse = rng.random((130,114)).astype('f4')
    fine = rng.random((514,450)).astype('f4')
    noise = .72*map_coordinates(coarse,[z/16,x/16],order=1,mode='nearest') + .28*map_coordinates(fine,[z/4,x/4],order=1,mode='nearest')
    region = np.zeros_like(roots)
    for site in sites.values():
        tx,tz = site['target']
        region |= ((x+.5)/16-tx)**2+((z+.5)/16-tz)**2 < site['radius']**2
    protected = (edge==1)|(route<=.65)|(basin['water_kind'][cz,cx]>0)|np.isin(edge,[11,12])
    edit = region & ~protected
    out = archived.copy()
    # Interleaved soil and turf patches, enriched at existing plant centres.
    fringe = (to_grass<.48+.38*noise)&(to_soil<.48+.40*noise)&(noise>.29)
    out[edit & fringe & ~stone] = 234
    near = (root_dist < .22+.30*noise)&(to_soil<1.15)&(noise>.31)
    out[edit & near & ~stone] = 235
    # At rock toes spread earth on soil; reserve moss for sheltered hollows.
    floor_height = basin['ground'][:128,:112]
    hollow = gaussian_filter(floor_height,1.0)-floor_height
    shelter = (hollow[cz,cx]>-.05)&((wet>.20)|(sun<.52))
    out[edit & ~stone & (to_stone<.32+.30*noise) & (noise>.35)] = 237
    out[edit & stone & shelter & (to_soil<.58) & (noise>.48)] = 236
    out[edit & (archived==53) & (root_dist>.45) & (noise>.53)] = 237
    assert np.array_equal(out[~edit],archived[~edit])
    return archived,out,forest_weight,region

def world_pixels(cam):
    h,w = cam['depth'].shape
    j,i = np.indices((h,w))
    rays = np.stack([(i+.5-w*.5)/cam['focal'],(h*.5-j-.5)/cam['focal'],np.ones((h,w))],axis=-1)
    world = cam['eye'] + (rays @ cam['basis'].T)/np.where(cam['depth']>0,cam['depth'],1.)[:,:,None]
    return world

def paint_ground(cam, bas, fields, shadowcam):
    world = world_pixels(cam)
    x,y,z = world.transpose(2,0,1)
    px = np.clip(np.floor(x*16).astype(int),0,1791)
    pz = np.clip(np.floor(z*16).astype(int),0,2047)
    ix,iz = px//16,pz//16
    u,v = x-ix,z-iz
    a,b,c,d = bas['corners'][iz,ix].transpose(2,0,1)
    h = a+np.where(u>=v,(b-a)*u+(d-b)*v,(d-c)*u+(c-a)*v)
    normal = np.stack([-np.where(u>=v,b-a,d-c),np.ones_like(x),-np.where(u>=v,d-b,c-a)],-1)
    normal /= np.linalg.norm(normal,axis=2,keepdims=True)
    mask = (cam['depth']>0)&(abs(y-h)<.003)&(x>=0)&(x<112)&(z>=0)&(z<128)&(bas['water_kind'][iz,ix]==0)
    shade = .77+.23*np.maximum(0,normal@cam['sun'])
    light = (world-shadowcam['eye'])@shadowcam['basis']
    sh,sw = shadowcam['depth'].shape
    sx = np.clip((sw/2+shadowcam['focal']*light[:,:,0]/light[:,:,2]).astype(int),0,sw-1)
    sy = np.clip((sh/2-shadowcam['focal']*light[:,:,1]/light[:,:,2]).astype(int),0,sh-1)
    depth = shadowcam['depth'][sy,sx]
    shadow = np.where((depth>0)&(light[:,:,2]>1/np.maximum(depth,1e-8)+.22),.72,1.)
    pal = palette()
    rng = np.random.default_rng(165)
    grain = rng.uniform(-.044,.044,size=(128,128))[pz%128,px%128]
    forest = fields[2][pz,px,None]*.45
    saved={}
    flecks = rng.uniform(0,1,(128,128))
    for i,name in enumerate(('before','after')):
        typ = fields[i][pz,px]
        pigment = pal[typ]*(1-forest)+np.array([96,77,54])*forest
        # Top-down flecks indicate short grass or fines at sub-clump scales.
        # They are pigment, not new plant instances or an extra alpha layer.
        fg = flecks[(pz+px//4)%128,(px//2)%128]
        bare = (fg>.76)&(typ==234)
        stub = (fg>.61)&np.isin(typ,[234,235])
        pigment[stub] = pigment[stub]*.72+np.array([102,132,68])*.28
        pigment[bare] = pigment[bare]*.52+np.array([145,115,82])*.48
        chips = (fg>.82)&np.isin(typ,[236,237])
        pigment[chips] = pigment[chips]*.66+np.array([141,140,119])*.34
        # Root-side litter is a partial deposit over the original substrate.
        under = pal[bas['material'][iz,ix]]
        pigment = np.where((typ==53)[:,:,None],.5*(pigment+under),pigment)
        for mode,albedo,lightness,cast in [('normal',pigment,shade+grain,shadow),
               ('no-shadow',pigment,shade+grain,1.),('flat-shadow',169.,shade,shadow),
               ('flat',169.,shade,1.),('unlit',169.,np.ones_like(shade),1.),('material-unlit',pigment,1+grain,1.)]:
            rgb = np.broadcast_to(albedo,np.shape(pigment))*(lightness*cast)[:,:,None]
            color = cam['col'].copy()
            color[mask] = np.clip(rgb[mask],0,255).astype('u1')
            saved[name+'-'+mode]=color
    return saved
