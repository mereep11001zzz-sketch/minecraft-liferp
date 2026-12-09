"""Apply the shared land view to the archived design renderer (no game code)."""
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parents[2]

def land_header(original, revised=True):
    """Return the wave scene header with the p24 timber and canopy of this version."""
    with ZipFile(DESIGN / 'phase-02-tree-source.zip') as z:
        specimen = z.read('coast127.cpp').decode()
        blades = z.read('coastal_sprays.h').decode()
    begin = original.index('void newTree(')
    end = original.index('void meadow(', begin)
    tree = specimen[specimen.index('void newTree('):specimen.index('int main(')]
    if revised:
        blades = (HERE/'coastal_sprays_v2.h').read_text()
    out = blades + '\n' + original[:begin] + tree + original[end:]
    # On the distant headland, use the same authored branch family at the saved
    # root height; its rocky surface sits above ground(x,z).
    before = 'spruce(x+.85,z+1,H+y,2.5+r(i,8)*2.,i);'
    after = ('{size_t start=tri.size();double xx=x+.85,zz=z+1;newTree(xx,zz,i,3);'
             'V shift{0,H+y-ground(xx,zz),0};for(size_t k=start;k<tri.size();++k){'
             'auto &t=tri[k];t.a=t.a+shift;t.b=t.b+shift;t.c=t.c+shift;'
             't.lo=t.lo+shift;t.hi=t.hi+shift;}}')
    assert before in out
    if not revised:
        return out
    out = out.replace(before, after)
    start = out.index('  double score=soil(u,v)')
    stop = out.index('  if(rockscene&&score', start)
    # Map foliage opacity and pigment in an orthonormal frame, also used by
    # the editable specimen. Both triangles in a coplanar blade share a grid.
    point = out.index('void cast(')
    out = out[:point] + """
      void coastLeafUV(V n,V pos,int &u,int &v){
        V tangent=cross(V{0,1,0},n);
        tangent=dot(tangent,tangent)<.000001?V{1,0,0}:unit(tangent);
        V bitangent=cross(n,tangent);
        u=floor(dot(pos,tangent)*16);v=floor(dot(pos,bitangent)*16);
      }
    """ + out[point:]
    a=out.index('int U=abs(t.n.x)')
    b=out.index('a=(U%16',a)
    out=out[:a]+'int U,T;coastLeafUV(t.n,pos,U,T);'+out[b:]
    start = out.index('  double score=soil(u,v)')
    stop = out.index('  if(rockscene&&score', start)
    # Neighbouring texels share compact, irregular pockets. The retained
    # soil/shelter field remains the large-scale control in both habitats.
    field = """
      auto pocket=[&](double scale, int seed){
        const double x=u*scale, z=v*scale;
        int i=floor(x), j=floor(z);
        double a=x-i,b=z-j;
        a=a*a*(3-2*a); b=b*b*(3-2*b);
        return (1-b)*((1-a)*r(i,j,seed)+a*r(i+1,j,seed))
             + b*((1-a)*r(i,j+1,seed)+a*r(i+1,j+1,seed));
      };
      double score=soil(u,v)+1.06*(pocket(.91,72)-.5)
                            +.44*(pocket(3.70,75)-.5);
    """
    out=out[:start] + field + out[stop:]
    marker='int tileX=floor(u/16.)'
    out=out.replace(marker,'if(m==LEAF){coastLeafUV(shape.n,p,u,v);}'+marker)
    return out
