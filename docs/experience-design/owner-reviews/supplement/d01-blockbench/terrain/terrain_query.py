"""Read-only height/contact queries against saved Blockbench terrain originals.

No analytic substitute is used for candidate heights. Every answer comes from
the same saved mesh triangle that the review renderer reads. Coordinates are
world metres. Missing ground returns NaN. This is a design query, not game code.
"""
from pathlib import Path
from functools import lru_cache
import json, math
import numpy as np

HERE=Path(__file__).resolve().parent

class TerrainQuery:
    def __init__(self,scene):
        path=Path(scene)
        if path.suffix!='.bbmodel':path=HERE/(str(scene)+'.bbmodel')
        doc=json.loads(path.read_text());origin=np.asarray(doc.get('unhandled_root_fields',{}).get('world_origin_m',[0,0,0]),float)
        triangles=[];names=[]
        for element in doc['elements']:
            if not element.get('visibility',True):continue
            if element['type']!='mesh' or any(element.get('rotation',[0,0,0])):raise ValueError('Baked meshes only')
            verts=element['vertices']
            for face in element['faces'].values():
                points=np.array([verts[k] for k in face['vertices']],float)/16+origin
                for k in range(1,len(points)-1):
                    tri=points[[0,k,k+1]];normal=np.cross(tri[1]-tri[0],tri[2]-tri[0])
                    if normal[1]>1e-10:triangles.append(tri);names.append(element['name'])
        self.triangles=np.asarray(triangles);self.names=names;self.path=path;self.bins={};self.bin_width=4.
        for i,t in enumerate(self.triangles):
            lo=np.floor(t[:,[0,2]].min(0)/self.bin_width).astype(int);hi=np.floor(t[:,[0,2]].max(0)/self.bin_width).astype(int)
            for x in range(lo[0],hi[0]+1):
                for z in range(lo[1],hi[1]+1):self.bins.setdefault((x,z),[]).append(i)

    def height(self,x,z,return_body=False):
        x,z=np.broadcast_arrays(np.asarray(x,float),np.asarray(z,float));shape=x.shape
        out=np.full(x.size,np.nan);body=np.empty(x.size,object);body[:]=None
        for k,(xx,zz) in enumerate(zip(x.ravel(),z.ravel())):
            ids=self.bins.get((math.floor(xx/self.bin_width),math.floor(zz/self.bin_width)),[])
            if not ids:continue
            t=self.triangles[ids];a=t[:,0];u=t[:,1]-a;v=t[:,2]-a;q=np.array([xx,zz])-a[:,[0,2]]
            det=u[:,0]*v[:,2]-u[:,2]*v[:,0]
            s=(q[:,0]*v[:,2]-q[:,1]*v[:,0])/det;r=(u[:,0]*q[:,1]-u[:,2]*q[:,0])/det
            good=(s>=-1e-9)&(r>=-1e-9)&(s+r<=1+1e-9)
            if not good.any():continue
            yy=np.where(good,a[:,1]+s*u[:,1]+r*v[:,1],-np.inf);j=int(np.argmax(yy))
            out[k]=yy[j];body[k]=self.names[ids[j]]
        out=out.reshape(shape);body=body.reshape(shape)
        if out.ndim==0:return (float(out),body.item()) if return_body else float(out)
        return (out,body) if return_body else out

    def footprint_support(self,x,z,width=.60):
        """Highest support under an axis-aligned square, including triangle edges.

        Each surface triangle is clipped to the square in XZ; extrema of its
        linear height occur at vertices of that clipped polygon. This therefore
        also handles narrow ledges that centre-only or four-corner samples miss.
        """
        half=width/2;lo=np.array([x-half,z-half]);hi=np.array([x+half,z+half]);ids=set()
        for bx in range(math.floor(lo[0]/self.bin_width),math.floor(hi[0]/self.bin_width)+1):
            for bz in range(math.floor(lo[1]/self.bin_width),math.floor(hi[1]/self.bin_width)+1):ids.update(self.bins.get((bx,bz),[]))
        result=-np.inf
        for i in ids:
            tri=self.triangles[i];poly=[p.copy() for p in tri]
            for axis,bound,sign in [(0,lo[0],1),(0,hi[0],-1),(2,lo[1],1),(2,hi[1],-1)]:
                if not poly:break
                clipped=[]
                for j,a in enumerate(poly):
                    b=poly[(j+1)%len(poly)];inside_a=(a[axis]-bound)*sign>=-1e-10;inside_b=(b[axis]-bound)*sign>=-1e-10
                    if inside_a:clipped.append(a)
                    if inside_a!=inside_b:
                        q=a+(b-a)*((bound-a[axis])/(b[axis]-a[axis]));clipped.append(q)
                poly=clipped
            if poly:result=max(result,max(p[1] for p in poly))
        return float(result) if np.isfinite(result) else float('nan')

@lru_cache(maxsize=8)
def query(scene='futaiwa-a'):return TerrainQuery(scene)

def visible_height(x,z,scene='futaiwa-a',return_body=False):return query(scene).height(x,z,return_body)
def footprint_support(x,z,scene='futaiwa-a',width=.60):return query(scene).footprint_support(x,z,width)
