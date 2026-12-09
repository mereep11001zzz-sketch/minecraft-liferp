// Design camera. The rays, first opaque hit and time-varying geometric occlusion are
// baked from the shared D01 triangle scene. +X east, +Y up, +Z south.
#include "terrain.hpp"
#include <fstream>
constexpr int shadowSteps = 17;
constexpr double pi = 3.141592653589793;
void store(std::ofstream& file, V v) {
    float p[3] = {float(v.x),float(v.y),float(v.z)};
    file.write(reinterpret_cast<char*>(p),sizeof(p));
}
int main(int argc, char** argv) {
    if(argc!=4) return 1;
    int W=std::stoi(argv[1]), H=std::stoi(argv[2]);
    newland=true; rockscene=false;scene(false);build(0,tri.size());
    V eye={3.75,1.79,1.9}; std::ofstream file(argv[3],std::ios::binary);
    for(int y=0;y<H;y++) {
        std::vector<std::array<float,30>> row(W);
        #pragma omp parallel for schedule(dynamic,16)
        for(int x=0;x<W;x++) {
            double az=((x+.5)/W-.5)*210*pi/180;
            double elev=(45.-(y+.5)/H*74.)*pi/180;
            V dir={sin(az)*cos(elev),sin(elev),cos(az)*cos(elev)};
            Hit hit;cast(0,eye,dir,{1/dir.x,1/dir.y,1/dir.z},hit);
            auto &v=row[x];v={};v[0]=dir.x;v[1]=dir.y;v[2]=dir.z;v[12]=-1;
            if (hit.i<0) continue;
            V p=eye+dir*hit.t, n=tri[hit.i].n;
            if(dot(n,dir)>0)n=n*(-1);
            V c=material(tri[hit.i],p,n);
            for(int k=0;k<3;k++){v[3+k]=p[k];v[6+k]=n[k];v[9+k]=c[k];}
            v[12]=tri[hit.i].m;
            for(int step=0;step<shadowSteps;step++){
                double a=(.003+.994*step/(shadowSteps-1))*pi;
                V sunray={cos(a),sin(a)*.56,sin(a)*sqrt(1.-.56*.56)};
                Hit shadow;cast(0,p+n*.015,sunray,{1/sunray.x,1/sunray.y,1/sunray.z},shadow,true);
                v[13+step]=shadow.i<0;
            }
        }
        file.write(reinterpret_cast<char*>(row.data()), W*30*sizeof(float));
    }
}
