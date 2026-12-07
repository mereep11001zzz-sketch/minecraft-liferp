"""Tree silhouettes for the fixed planting survey. World unit is one metre."""
import math
import numpy as np
from PIL import Image, ImageDraw
import random


def axis(angle):
    return np.array([math.cos(angle), 0., math.sin(angle)])


def px(value):
    return max(1., round(value * 16.)) / 16.


def beam(mesh, start, end, width, mat, tint):
    """Box-section limb. The long UV axis follows the grain; one texel is 1/16 m."""
    start, end = np.asarray(start), np.asarray(end)
    v = end - start
    run = np.linalg.norm(v)
    v /= run
    right = np.cross(v, [0., 0., 1.])
    right /= np.linalg.norm(right)
    cross = np.cross(v, right)
    width = px(width)
    half = width / 2
    # Slight end overlap at forks avoids a butt seam at the intersection.
    start = start - v*.04
    end = end + v*.04
    run += .08
    offsets = [half*(i*right+j*cross) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    for k in range(4):
        a, b = offsets[k], offsets[(k+1)%4]
        uv = np.array([(k*width,run),(k*width,0),((k+1)*width,0),((k+1)*width,run)])/4
        mesh.quad([start+a, end+a, end+b, start+b], mat, tint, uv)
    mesh.quad([end+a for a in offsets],mat,tint)


def crown(mesh, center, dims, mat, tint):
    """One rectangular group of leaves; keep leaf paintings continuous across its faces."""
    cx, cy, cz = center
    w,h,d = [px(n) for n in dims]
    vertices = np.array([[cx+i*w/2,cy+j*h/2,cz+k*d/2] for i,j,k in
                   [(-1,-1,-1),(1,-1,-1),(1,-1,1),(-1,-1,1),(-1,1,-1),(1,1,-1),(1,1,1),(-1,1,1)]])
    for ids,uvaxes in [((4,7,6,5),(0,2)),((0,1,2,3),(0,2)),((0,4,5,1),(0,1)),((1,5,6,2),(2,1)),((2,6,7,3),(0,1)),((3,7,4,0),(2,1))]:
        face=vertices[list(ids)]
        uvs=face[:,uvaxes].copy()
        if uvaxes[1]==1:
            uvs[:,1] *= -1
        mesh.quad(face,mat,tint,uvs/4)


def falling_bough(mesh, root, direction, run, breadth, thickness, drop, material, tint):
    """A rectangular needle bough is broader near the stem and falls toward its free end."""
    direction=np.asarray(direction)
    side=np.array([-direction[2],0.,direction[0]])
    top=np.array([0.,1.,0.])
    outer=root+direction*run-top*drop
    inner=root-direction*run*.10
    coords=[inner-side*breadth*.5, inner+side*breadth*.5, outer+side*breadth*.32, outer-side*breadth*.32]
    topcoords=[v+top*thickness*(1. if i<2 else .59) for i,v in enumerate(coords)]
    for face in [topcoords,coords[::-1]]+[[coords[i],coords[(i+1)%4],topcoords[(i+1)%4],topcoords[i]] for i in range(4)]:
        q=np.asarray(face); normal=np.cross(q[1]-q[0],q[2]-q[0])
        if abs(normal[1])>.4*np.linalg.norm(normal):
            uv=np.stack([q@direction,q@side],axis=1)/4
        else:
            span=q[1]-q[0]; span/=np.linalg.norm(span)
            uv=np.stack([q@span,-q[:,1]],axis=1)/4
        mesh.quad(q,material,tint,uv)


def lean_tree(mesh,x,y,z,form,r,h,s):
    # The original survey drew four colours, then three values per conifer tier,
    # or an angle and six values per broadleaf limb. Preserve its exact stream.
    samples = [r.random() for _ in range(4)]
    if form == 'ridge_pine':
        tiers = [[r.random() for _ in range(3)] for tier in range(5)]
    else:
        direction = r.random()
        arms = [[r.random() for _ in range(6)] for arm in range(4 if form == 'water_alder' else 3)]
    leaf_tint = np.array([.97+.055*samples[1], 1., .95+.07*samples[2]])*(.96+.07*samples[0])
    wood_tint = np.full(3,.95+.10*samples[3])
    foot = np.array([x,y,z])
    up = np.array([0.,1.,0.])
    wood, leaf = {'wind_oak':(8,11),'ridge_pine':(9,12),'water_alder':(10,13)}[form]
    def limb(a,b,width): beam(mesh,a,b,width,wood,wood_tint)
    def foliage(c,d,v=1.): crown(mesh,c,d,leaf,leaf_tint*v)
    if form=='ridge_pine':
        # Single straight leader, two load-bearing lower limbs, three whorls and a tip.
        head = foot + up*(h*.865) + axis(2*math.pi*tiers[0][0])*.12
        trunk = lambda frac: foot+(head-foot)*(frac/.865)
        limb(foot-up*.22,head,h*.069)
        azimuth=2*math.pi*tiers[1][0]
        for i,(level,span,hh) in enumerate([(.425,1.,.128),(.628,.78,.141),(.804,.51,.130)]):
            bearing=azimuth+i*.91
            bough_count=3 if i==0 else 2
            for arm in range(bough_count):
                course=axis(bearing+arm*2*math.pi/bough_count)
                run=s*span*(.89+.12*tiers[i][1])
                origin=trunk(level)-course*.07
                if i==0:
                    attach=trunk(.275+.018*arm)
                    tip=origin+course*run*.66-up*h*.060
                    limb(attach,tip,h*.030)
                falling_bough(mesh,origin,course,run,s*span*1.11,h*hh,h*(.09 if i<2 else .056),leaf,leaf_tint*(.96+.025*i))
        # A quarter-turn of the middle whorl leaves the leader visible in two short intervals.
        foliage(trunk(.927),(s*.38,h*.14,s*.41),1.03)
    elif form=='wind_oak':
        # Broad, windswept crown. The long limb and two short forks support a staggered roof.
        direction = -.28 + (direction-.5)*1.17
        forward=axis(direction); across=axis(direction+math.pi/2)
        fork=foot+up*h*.465+forward*.24
        limb(foot-up*.18,fork,h*.102)
        end1=fork+forward*s*(.67+.12*arms[0][0])+across*s*.15+up*h*(.185+.040*arms[0][1])
        end2=fork-forward*s*.48+across*s*.31+up*h*.26
        end3=fork-across*s*.48+forward*s*.04+up*h*.29
        for tip,w in [(end1,.068),(end2,.063),(end3,.056)]: limb(fork,tip,h*w)
        foliage(end1+forward*s*.12+up*.28,(s*1.23,h*.177,s*.87),.99)
        foliage(end2+up*.28,(s*1.07,h*.173,s*1.04),.965)
        foliage(end3+up*.33,(s*1.16,h*.18,s*.96),1.)
        foliage(fork+forward*s*.18+up*h*.358,(s*1.19,h*.172,s*.98),1.025)
        # Single off-centre crest; two irregular shoulder edges, no staircase ring.
        foliage(end1+forward*s*.04+up*h*.174,(s*.78,h*.108,s*.76),1.005)
        foliage(end2-across*s*.12+up*h*.166,(s*.72,h*.11,s*.73),1.005)
    else:
        # Moist bank: low stool, three unequal ascending stems. Small windows between
        # the tops show where the paired tall leaders part, even at normal play distance.
        along=axis(2*math.pi*direction); across=axis(2*math.pi*direction+math.pi/2)
        fork=foot+up*h*.245+along*.09
        limb(foot-up*.16,fork,h*.095)
        stems=[(along*s*.50+across*s*.12, .715, .059, .91,.90,.31),
               (-along*s*.53+across*s*.18,.62,.062,.93,.82,.30),
               (-across*s*.63-along*s*.08,.525,.052,.87,.81,.265)]
        tips=[]
        for i,(offset,level,diam,wx,wz,hh) in enumerate(stems):
            target=foot+offset+up*h*(level+.025*(arms[i][0]-.5))
            limb(fork,target,h*diam)
            foliage(target+up*h*hh*.27,(s*wx,h*hh*.81,s*wz),.97+.026*i)
            foliage(target+offset*.30+up*h*hh*.04,(s*wx*.59,h*hh*.46,s*wz*.61),.975)
            if i<2:
                foliage(target-offset*.13+up*h*hh*.77,(s*wx*.64,h*hh*.48,s*wz*.73),1.015)


def tree_tiles(tiles):
    """Six tree-only replacement tiles. Late assignment keeps the original ground/grass RNG exact."""
    tiles=tiles.copy()
    palettes = [
        ('#554632','#756448','#827051','#958060'),
        ('#585141','#776b56','#877962','#998b70'),
        ('#5b5646','#796f59','#898169','#a1977a'),
        ('#536b39','#687e45','#738a4d','#819457'),
        ('#3d5848','#516a4f','#5e795a','#6e865f'),
        ('#4e6948','#638052','#76925e','#829b67')]
    for idx,palette in enumerate(palettes):
        rng=random.Random(70091+idx*67)
        im=Image.new('RGBA',(64,64),palette[1]); d=ImageDraw.Draw(im)
        def blocks(x,y,cluster,c):
            for a,b,w,h in cluster:
                for ox in (-64,0,64):
                    for oy in (-64,0,64):
                        d.rectangle((x+a+ox,y+b+oy,x+a+w-1+ox,y+b+h-1+oy),fill=c)
        if idx<3:
            # Vertical grain and a few bark breaks. The alder has short horizontal lenticels.
            for k in range(67 if idx==2 else 60):
                x,y=rng.randrange(64),rng.randrange(64)
                length=rng.randrange(5,13); width=rng.choice([1,2,2])
                shape=[(0,0,width,length),(1,length-2,width,3)]
                if idx==2 and k%3==0: shape=[(0,0,3,1),(2,1,3,1)]
                blocks(x,y,shape,palette[rng.choice([0,2,2,2,3])])
        else:
            for k in range(94):
                x,y=rng.randrange(64),rng.randrange(64)
                if idx==3: shape=[(0,1,4,2),(1,0,3,1),(2,3,4,2)]
                elif idx==4: shape=[(0,0,2,3),(1,2,2,3),(2,4,2,2)]
                else: shape=[(0,1,3,3),(1,0,2,1),(3,2,2,2)]
                color=palette[rng.choice([0,2,2,3])]
                blocks(x,y,shape,color)
            for k in range(82 if idx!=5 else 96):
                blocks(rng.randrange(64),rng.randrange(64),[(0,1,2,2),(1,0,2,1),(2,2,1,2)],(0,0,0,0))
        tiles[8+idx]=np.asarray(im)
    return tiles
