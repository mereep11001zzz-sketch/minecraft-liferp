"""Offline rock appearance. Keep geometry, rock boundaries, and water intact."""
from collections import defaultdict
import heapq
import numpy as np
from PIL import Image, ImageDraw, ImageColor


def normalized(vec):
    return vec / max(1e-12, np.linalg.norm(vec))


def bedding_tile():
    """Four metres of weathered rock, drawn at 16 texels/m on the bed planes."""
    base='#898e87'
    tile=Image.new('RGBA',(64,64),base)
    draw=ImageDraw.Draw(tile)
    # The lighter broken mineral and the cooler cavity are related to the same lip.
    colours={'a':'#949a8e','l':'#a6aa99','m':'#7c867d','d':'#707b76','c':'#626e6b','r':'#87897b'}
    def patch(x,y,rows,palette=None,flip=False):
        palette=palette or colours
        if flip:
            rows=[row[::-1] for row in rows]
        for v,row in enumerate(rows):
            for u,mark in enumerate(row):
                if mark!='.':tile.putpixel(((x+u)%64,(y+v)%64),ImageColor.getrgb(palette[mark])+(255,))
    # Joined patches of weathered stone, not evenly scattered dots. Boundaries
    # step across the bedding direction and open into wide, quiet interiors.
    def field(x,y,outline,colour):
        for dx in (-64,0,64):
            for dy in (-64,0,64):
                draw.polygon([(x+dx+u,y+dy+v) for u,v in outline], fill=colour)
    for x,y,outline,colour in [
        (3,1,[(0,5),(4,2),(9,2),(11,0),(17,0),(18,4),(15,6),(14,9),(10,9),(7,12),(2,12),(4,9),(0,8)],'#969a8e'),
        (12,15,[(0,8),(1,5),(7,5),(10,1),(13,0),(15,3),(14,8),(10,8),(7,12),(1,13)],'#7b847d'),
        (34,0,[(0,1),(5,0),(6,2),(12,2),(12,5),(15,6),(15,12),(12,15),(8,13),(5,13),(3,9),(3,5),(0,5)],'#7a827c'),
        (47,11,[(0,2),(5,0),(7,4),(14,4),(16,7),(16,12),(11,15),(7,11),(4,11),(2,8),(0,8)],'#95998e'),
        (62,24,[(0,5),(6,3),(9,0),(13,0),(14,5),(11,7),(9,11),(3,13),(0,9)],'#92998e'),
        (27,24,[(0,1),(4,2),(11,0),(12,2),(16,3),(19,8),(15,9),(10,6),(6,7),(3,4),(0,4)],'#99a093'),
        (14,36,[(0,2),(6,0),(12,3),(14,3),(15,7),(11,10),(10,14),(6,13),(5,9),(0,8)],'#7e867e'),
        (35,37,[(0,8),(3,4),(8,3),(11,0),(15,1),(14,6),(10,11),(6,12),(1,10)],'#9a9e90'),
        (52,43,[(0,1),(3,0),(6,1),(9,1),(9,4),(14,7),(14,13),(9,14),(6,11),(3,12),(2,8),(0,8)],'#7a847f'),
        (25,54,[(0,3),(4,2),(5,0),(11,0),(13,4),(12,7),(8,8),(8,11),(3,12),(4,7),(0,6)],'#94998d'),
        (3,55,[(0,5),(2,3),(8,2),(10,0),(14,1),(14,4),(10,7),(2,8)],'#838b81'),
        (42,58,[(0,1),(6,0),(7,2),(12,3),(14,6),(9,8),(7,7),(3,8),(2,5),(0,4)],'#93998f'),
    ]:
        field(x,y,outline,colour)
    # A broad flake with a split tip, a stepped cleft, a side-lit mineral and a
    # fractured pocket. Do not fill every surface with all four motifs.
    flake=['......aa....','.....aaaaa..','...aaaaall..','..aaalllaa..','aallaammm...','..mmmmm.....','..mm........']
    cleft=['.....mm...','....mmm...','...mmdm...','...mdcl...','..mdcla...','.mdlaa....','dmaa......','ma........']
    mineral=['....aa.....','...allla...','..alllal...','aaaalamm...','.aammmm....','...mmm.....']
    hollow=['...mmm....','..mmddd...','.mmdddmm..','.mddlmm...','..dllaa...','...laa....','....a.....']
    thin=['....aaaa..','...aaa....','..mmla....','.mmdm.....','mm........']
    grit=['..aa.','.amm.','mmm..']
    warm=dict(colours,a='#949588',l='#a2a492',m='#83887e',d='#767e75')
    cool=dict(colours,a='#92998e',l='#a2a99a',m='#7d8780',d='#6e7a76')
    for x,y,shape,pal,flip in [
        (6,2,flake,warm,False),(19,7,thin,warm,True),(24,2,grit,cool,False),
        (40,0,cleft,cool,False),(48,4,hollow,cool,True),(50,14,grit,warm,True),
        (59,17,mineral,cool,False),(7,22,hollow,warm,False),(1,30,thin,cool,False),
        (23,19,flake,cool,True),(33,21,grit,cool,True),(37,17,thin,cool,True),
        (42,32,mineral,warm,True),(52,34,thin,cool,True),(48,41,grit,warm,False),
        (17,37,cleft,cool,True),(9,43,thin,cool,True),(20,47,grit,cool,False),
        (56,48,hollow,cool,False),(1,54,grit,warm,False),(3,59,thin,warm,True),
        (25,55,mineral,warm,True),(35,59,thin,cool,True),(34,49,grit,warm,False),
    ]:
        patch(x,y,shape,pal,flip)

    def seam(x,y,points,colour):
        for i in (-64,0,64):
            for j in (-64,0,64):
                draw.line([(x+i+u,y+j+v) for u,v in points],fill=colour,width=1)
    # Incomplete bedding, an offset junction, and quiet material between them.
    seam(1,17,[(0,1),(4,1),(5,0),(9,0)],'#798078')
    seam(1,17,[(1,2),(4,2),(5,1)],'#9da493')
    seam(28,39,[(0,7),(2,5),(5,5),(7,3),(9,3),(11,1),(13,1)],'#697470')
    seam(28,39,[(1,7),(3,6),(6,6),(7,5)],'#a5a997')
    seam(28,39,[(6,4),(5,2),(5,0),(4,-1),(4,-3)],'#77817a')
    seam(52,61,[(0,2),(3,2),(5,1),(7,1)],'#78817b')
    return np.asarray(tile)


def rock_faces(vertices):
    """Group edge-connected rock triangles by plane fit and normal variation.

    Original positions and triangle winding stay exactly as stored. Bounding the
    plane residual and keeping near-vertical walls separate preserves ledge lips.
    """
    result = vertices.copy()
    tris = result.reshape(-1, 3, result.shape[-1])
    idx = np.flatnonzero(tris[:,0,8] == 5)
    if not len(idx):
        return result, {}
    pts = tris[idx,:,:3].astype(float)
    norms = tris[idx,0,3:6].astype(float)
    cross = np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
    area = np.linalg.norm(cross,axis=1)/2
    # Ignore collapsed placeholder faces left at one tapering edge.
    active = np.flatnonzero(area>1.e-8)
    edges = defaultdict(list)
    for k in active:
        xyz = [tuple(row) for row in pts[k]]
        for a,b in ((0,1),(1,2),(2,0)):
            edges[tuple(sorted((xyz[a],xyz[b])))].append(k)
    neighbours = {i:set() for i in active}
    for pair in edges.values():
        if len(pair) != 2:
            continue
        a,b = pair
        if (abs(norms[a,1])<.01) != (abs(norms[b,1])<.01):
            continue
        if norms[a] @ norms[b] < .67:
            continue
        neighbours[a].add(b)
        neighbours[b].add(a)
    members = {i:[i] for i in active}
    queue = []

    def consider(a,b):
        if a>b:
            a,b=b,a
        union=members[a]+members[b]
        ids=np.array(union)
        normal=normalized(np.sum(norms[ids]*area[ids,None],axis=0))
        if np.min(norms[ids]@normal)<.82:
            return
        corners=pts[ids].reshape(-1,3)
        thickness=np.ptp(corners@normal)
        extent=np.ptp(corners,axis=0)
        if thickness > .51 or extent.max()>12:
            return
        # Prefer co-planar windward surfaces, then merge residual small cells.
        score=thickness+0.12*(1.-np.min(norms[ids]@normal))+.0025*max(extent)
        heapq.heappush(queue,(float(score),a,b,len(members[a]),len(members[b])))

    for a, adj in neighbours.items():
        for b in adj:
            if a<b:
                consider(a,b)
    while queue:
        _,a,b,la,lb=heapq.heappop(queue)
        if a not in members or b not in members or len(members[a])!=la or len(members[b])!=lb:
            continue
        members[a].extend(members.pop(b))
        adj=(neighbours[a]|neighbours.pop(b))-{a,b}
        neighbours[a]=adj
        for k in adj:
            neighbours[k].discard(b)
            neighbours[k].add(a)
            consider(a,k)

    for group in members.values():
        ids=np.array(group)
        n=normalized(np.sum(norms[ids]*area[ids,None],axis=0))
        # Strike, then dip. This gives the whole shelf a single sheet of UVs.
        # Horizontal beds favour the streamwise axis; steep walls follow their strike.
        tangent=np.cross(n,[0,1,0]) if abs(n[1])<.975 else np.array([1.,0,0])-n*n[0]
        tangent=normalized(tangent)
        if abs(tangent[0])>.52 and tangent[0]<0 or abs(tangent[0])<=.52 and tangent[2]<0:
            tangent=-tangent
        dip=normalized(np.cross(tangent,n))
        if dip[1]>.01:
            dip=-dip
        tris[idx[ids],:,3:6]=n
        tris[idx[ids],:,6]=pts[ids]@tangent/4.
        tris[idx[ids],:,7]=pts[ids]@dip/4.
    walls = sum(abs(norms[group[0],1])<.01 for group in members.values())
    return result, {'nondegenerate_rock_triangles':len(active),'shading_groups':len(members),
                    'wall_groups':int(walls),'shelf_groups':len(members)-int(walls),
                    'largest_group_triangles':max(map(len,members.values()))}


ROCK_SHADOW = r"""
// Reconstruct receiver depth at each shadow texel on this triangle.
// The physical shelf casts the shadow; its grouped normal only lights the material.
float stoneShadow(){
    vec3 p=lightp.xyz/lightp.w*.5+.5;
    if(p.z<0.||p.z>1.||any(lessThan(p.xy,vec2(0.)))||any(greaterThan(p.xy,vec2(1.))))return 1.;
    vec3 dx=dFdx(p),dy=dFdy(p);
    float det=dx.x*dy.y-dx.y*dy.x;
    vec2 grad=vec2(0.);
    if(abs(det)>1e-13)
        grad=vec2(dx.z*dy.y-dx.y*dy.z,dx.x*dy.z-dx.z*dy.x)/det;
    vec3 realNormal=normalize(cross(dFdx(pos),dFdy(pos)));
    if(dot(realNormal,norm)<0.)realNormal=-realNormal;
    float facing=dot(realNormal,sunDir);
    if(facing<.025) return 0.;
    vec2 cells=vec2(textureSize(shadows,0));
    float sum=0.;
    for(int i=-1;i<=1;++i)for(int j=-1;j<=1;++j){
        vec2 uv=(floor(p.xy*cells+vec2(i,j)*1.12)+.5)/cells;
        float receiver=p.z+clamp(dot(grad,uv-p.xy),-.034,.034);
        sum+=step(receiver-.0015,texture(shadows,uv).r);
    }
    return smoothstep(.025,.22,facing)*sum/9.;
}
"""

def fragment_shader(source):
    source=source.replace('float shadow(){','float shadowWithNormal(vec3 chosenNormal){',1)
    source=source.replace('abs(norm.y)','abs(chosenNormal.y)',1)
    source=source.replace('out vec4 col;', 'in vec3 physicalNormal;in vec2 physicalUV;\n'+
                           'float shadow(){return shadowWithNormal(norm);}' + ROCK_SHADOW+'\nout vec4 col;',1)
    source=source.replace('vec3 n=normalize(norm);', 'vec3 n=normalize(norm);bool soilInStone=false;',1)
    mixed='int typ=k+bias>.49?5:3;surface=texture(atlas,vec3(uv,float(typ)));'
    replacement=mixed+"""
    if(mat==5&&typ==3){
        soilInStone=true;
        n=normalize(physicalNormal);
        surface=texture(atlas,vec3(physicalUV,3.));
    }"""
    source=source.replace(mixed,replacement)
    source=source.replace('float sh=shadow(); float d=distance(eye,pos);',
                          'float sh=soilInStone?shadowWithNormal(physicalNormal):(mat==5?mix(.18,1.,stoneShadow()):shadow()); float d=distance(eye,pos);')
    source=source.replace('if(mat==5){float strata=mod(floor(pos.y*16.),28.);if(strata<2.)intensity*=.91;}',
                          'if(soilInStone&&mod(floor(pos.y*16.),28.)<2.)intensity*=.91;')
    return source

def vertex_shader(source):
    extra = """layout(location=6) in vec3 oldNormal; layout(location=7) in vec2 oldUV;
out vec3 physicalNormal;out vec2 physicalUV;
"""
    return source.replace('void main(){pos=P;',extra+'void main(){physicalNormal=oldNormal;physicalUV=oldUV;pos=P;',1)


def upload(gpu, physical_vertices):
    """Bind five read-only baseline attributes for dirt exposed in mixed rock cells."""
    styled, stats=rock_faces(physical_vertices)
    packed=np.concatenate([styled,physical_vertices[:,3:8]],axis=1).astype(np.float32,copy=False)
    uploaded=gpu.geometry(packed)
    stride=packed.shape[1]*4
    offset=15
    for slot,width in ((6,3),(7,2)):
        gpu.g('EnableVertexAttribArray', None,gpu.U)(slot)
        gpu.g('VertexAttribPointer', None,gpu.U,gpu.I,gpu.U,gpu.B,gpu.I,gpu.V)(slot,width,5126,0,stride,offset*4)
        offset+=width
    return uploaded,stats
