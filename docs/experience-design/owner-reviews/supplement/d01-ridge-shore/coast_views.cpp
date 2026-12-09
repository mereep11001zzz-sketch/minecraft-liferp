// Orthographic specimen views. Use the same intersection, alpha, light and
// material functions used in the land part of the archived beach renderer.
#include "terrain.hpp"
int main(int argc,char**argv){
    if(argc!=3) return 2;
    newland=true;rockscene=false;
    newTree(-4.8,10.,127,1);build(0,tri.size());
    const double floor=ground(-4.8,10.); V target{-5.22,floor+2.12,10.24};
    const bool edge=std::string(argv[1])=="under";
    V forward=unit(edge?V{.64,.47,.73}:V{.48,.02,.87});
    V right=unit(cross(V{0,1,0},forward)),up=cross(forward,right);
    constexpr int W=720,H=480;double scale=edge?69:69;
    FILE* out=fopen(argv[2],"wb");fprintf(out,"P6\n%d %d\n255\n",W,H);
    for(int y=0;y<H;++y)for(int x=0;x<W;++x){
        V o=target-forward*60.+right*((x+.5-W*.5)/scale)+up*((H*.5-y-.5)/scale);
        V inv{1./forward.x,1./forward.y,1./forward.z};Hit hit;cast(0,o,forward,inv,hit);
        V color=mix(V{208,226,226},V{235,234,211},(double)y/H);
        if(hit.i>=0){
            const auto&t=tri[hit.i];V p=o+forward*hit.t,n=t.n;
            if(dot(n,forward)>0)n=n*(-1.);
            double lit=std::max(0.,dot(n,sun));
            Hit shadow;V si{1/sun.x,1/sun.y,1/sun.z};
            cast(0,p+sun*.005,sun,si,shadow,true);
            color=material(t,p,n)*(.75+(shadow.i<0?.35:.055)*lit);
        }
        unsigned char rgb[3];for(int k=0;k<3;k++)rgb[k]=(unsigned char)cl(color[k],0,255);
        fwrite(rgb,1,3,out);
    }
    return fclose(out);
}
