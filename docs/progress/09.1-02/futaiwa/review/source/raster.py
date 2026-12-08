"""Single-threaded offline drawing. Original swatches; no game texture inputs."""
import math
import numpy as np
from numba import njit

PALETTE = np.full((256, 3), [111, 133, 67], dtype=np.uint8)
for ids, rgb in [
    ([1], (127,148,83)), ([2], (153,125,91)), ([3], (139,112,82)),
    ([4], (159,154,134)), ([5], (128,130,119)), ([6], (109,110,80)),
    ([7], (150,155,97)), ([8], (112,86,60)), ([9], (104,82,62)),
    ([10], (122,102,75)), ([11,23,220], (81,116,66)),
    ([12,24,221], (99,134,64)), ([13,25,222], (99,142,88)),
    ([30,188,189], (137,109,70)), ([190,191], (105,87,65)),
    ([208], (180,159,94)), ([211,212,215], (222,211,164)),
    ([213,214], (179,146,170)), ([225], (185,106,72)),
    ([226], (209,193,151)), ([227], (106,135,74)), ([230], (114,153,157)),
    ([231], (178,146,95)), ([232], (80,62,51)), ([233], (104,82,62))]:
    PALETTE[ids] = rgb

@njit
def grain(u, v, k):
    n = (u * 374761393 + v * 668265263 + k * 12497) & 0xffffffff
    n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
    return (n ^ (n >> 16)) & 255

@njit
def paint(points, uv, mat, shade, color, depth, focal, clay):
    h, w = depth.shape
    z = points[:,2]
    x = w * .5 + focal * points[:,0] / z
    y = h * .5 - focal * points[:,1] / z
    area = (y[1]-y[2])*(x[0]-x[2]) + (x[2]-x[1])*(y[0]-y[2])
    if abs(area) < .000001:
        return
    for j in range(max(0, math.floor(min(y))), min(h, math.ceil(max(y)))):
        for i in range(max(0, math.floor(min(x))), min(w, math.ceil(max(x)))):
            a = ((y[1]-y[2])*(i+.5-x[2]) + (x[2]-x[1])*(j+.5-y[2]))/area
            b = ((y[2]-y[0])*(i+.5-x[2]) + (x[0]-x[2])*(j+.5-y[2]))/area
            c = 1-a-b
            if min(a,b,c) < 0:
                continue
            a,b,c = a/z[0],b/z[1],c/z[2]
            inv = a+b+c
            if inv <= depth[j,i]:
                continue
            u = math.floor((a*uv[0,0]+b*uv[1,0]+c*uv[2,0])/inv*16)
            v = math.floor((a*uv[0,1]+b*uv[1,1]+c*uv[2,1])/inv*16)
            noise = grain(u,v,mat)
            leaf = mat in (11,12,13,23,24,25,220,221,222)
            if leaf and grain(u//2,v//2,mat)<30 and noise<205:
                continue
            factor = (noise/255-.5)*.095
            if 8 <= mat <= 10:
                factor += (grain(u,v//7,mat)/255-.5)*.28
            if mat==233:
                factor += (grain(u//7,v,mat)/255-.5)*.31
            if leaf:
                factor += (grain(u//3,v//3,mat)/255-.5)*.13
            mist = min(.29, max(0.,(1/inv-25)*.0035))
            for k in range(3):
                value = (170 if clay else PALETTE[mat,k])*(shade+(0 if clay else factor))
                color[j,i,k] = min(255,max(0,(1-mist)*value+mist*(189+10*k)))
            depth[j,i] = inv

@njit
def draw(world, mats, eye, basis, sun, col, depth, focal, clay):
    for t in range(len(world)):
        p = world[t].astype(np.float64)
        cam = (p-eye) @ basis
        if max(cam[:,2]) < .10:
            continue
        # Fast reject triangles entirely outside one side of the perspective frustum.
        if min(cam[:,0]*focal - depth.shape[1]*.5*cam[:,2])>0 or max(cam[:,0]*focal + depth.shape[1]*.5*cam[:,2])<0:
            continue
        if min(cam[:,1]*focal - depth.shape[0]*.5*cam[:,2])>0 or max(cam[:,1]*focal + depth.shape[0]*.5*cam[:,2])<0:
            continue
        n = np.cross(p[1]-p[0],p[2]-p[0])
        length = np.linalg.norm(n)
        if length < 1e-9:
            continue
        n /= length
        if np.dot(n, eye-p[0]) < 0:
            n = -n
        shade = .77 + .23 * max(0.,np.dot(n,sun))
        if clay==2:
            # Opaque review clay with sky/ground fill, to distinguish facets
            # that all face away from the shared key light.
            shade += .16*n[1]+.07*n[0]-.04*n[2]
        axis = np.argmax(np.abs(n))
        uv = np.empty((3,2))
        uv[:,0] = p[:,2] if axis==0 else p[:,0]
        uv[:,1] = p[:,2] if axis==1 else p[:,1]
        if min(cam[:,2]) >= .1:
            paint(cam,uv,mats[t],shade,col,depth,focal,clay)
        else:
            # Clip at the eye plane, interpolating object coordinates for texture lookup.
            clip = np.empty((4,3))
            tex = np.empty((4,2))
            count = 0
            for v in range(3):
                prev = (v+2)%3
                if (cam[v,2]>=.1) != (cam[prev,2]>=.1):
                    f = (.1-cam[prev,2])/(cam[v,2]-cam[prev,2])
                    clip[count] = cam[prev] + f*(cam[v]-cam[prev])
                    tex[count] = uv[prev] + f*(uv[v]-uv[prev])
                    count += 1
                if cam[v,2]>=.1:
                    clip[count], tex[count] = cam[v], uv[v]
                    count += 1
            for v in range(1,count-1):
                idx = np.array([0,v,v+1])
                paint(clip[idx],tex[idx],mats[t],shade,col,depth,focal,clay)
