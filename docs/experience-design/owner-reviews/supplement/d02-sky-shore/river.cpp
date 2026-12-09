// Offline texture rasterizer for the registered river cut. Coordinates are metres.
#include <cstdio>
#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;
struct V {double x,y,z; V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};} V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};} V operator*(double k)const{return{x*k,y*k,z*k};}};
V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
V norm(V a){return a*(1/max(1e-8,sqrt(dot(a,a))));}
struct Vertex{float x,y,z,u,v,id;};
struct Tex{int w,h;vector<unsigned char> rgb;};
int main(int n,char** v){
    FILE*f=fopen(v[1],"rb");int head[3];fread(head,4,3,f);vector<Tex> tex(head[0]);
    for(auto &t:tex){fread(&t.w,4,1,f);fread(&t.h,4,1,f);t.rgb.resize(t.w*t.h*4);fread(t.rgb.data(),1,t.rgb.size(),f);}
    int W=780,H=440;double focal=H/(2*tan(57*3.14159/360));
    const V eye{71.,64.97,86.8},fw=norm(V{62.5,65.70,90.4}-eye),rt=norm(cross(V{0,1,0},fw)),up=cross(fw,rt);
    const V sun=norm({.1253332,.555584,.822});
    FILE*sf=fopen(v[3],"rb");vector<unsigned char> sky(1024*512*3);fread(sky.data(),1,sky.size(),sf);fclose(sf);
    auto environment=[&](V ray){int x=int((atan2(ray.x,ray.z)/(2*3.14159265358979)+.5)*1024)%1024,y=clamp(int((.5-asin(clamp(ray.y,-1.,1.))/3.14159265358979)*512),0,511);int i=(x+1024*y)*3;return V{double(sky[i]),double(sky[i+1]),double(sky[i+2])};};
    vector<V> rgb(W*H);vector<double> depth(W*H,1e8);
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){
        V ray=norm(fw+rt*((x+.5-W/2)/focal)+up*((H/2-y-.5)/focal));
        rgb[y*W+x]=environment(ray);
    }
    auto draw=[&](Vertex *vs){
        V xyz[3];double z[3],xx[3],yy[3];
        for(int j=0;j<3;j++){auto a=vs[j];xyz[j]=V{a.x,a.y,a.z};V q=xyz[j]-eye;z[j]=dot(q,fw);
            xx[j]=W*.5+focal*dot(q,rt)/z[j];yy[j]=H*.5-focal*dot(q,up)/z[j];}
        if(min({z[0],z[1],z[2]})<=.02)return;
        double area=(yy[1]-yy[2])*(xx[0]-xx[2])+(xx[2]-xx[1])*(yy[0]-yy[2]);if(abs(area)<1e-5)return;
        int x0=max(0,int(floor(min({xx[0],xx[1],xx[2]})))),x1=min(W-1,int(ceil(max({xx[0],xx[1],xx[2]}))));
        int y0=max(0,int(floor(min({yy[0],yy[1],yy[2]})))),y1=min(H-1,int(ceil(max({yy[0],yy[1],yy[2]}))));
        int id=int(vs[0].id);auto&t=tex[id];V normal=norm(cross(xyz[1]-xyz[0],xyz[2]-xyz[0]));
        if(dot(normal,eye-xyz[0])<0)normal=normal*(-1);
        double L=.69+.37*max(0.,dot(normal,sun));
        for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
            double dx=x+.5-xx[2],dy=y+.5-yy[2],a=((yy[1]-yy[2])*dx+(xx[2]-xx[1])*dy)/area,b=((yy[2]-yy[0])*dx+(xx[0]-xx[2])*dy)/area,c=1.-a-b;
            if(min({a,b,c})<-.00001)continue;
            double D=1./(a/z[0]+b/z[1]+c/z[2]);int i=y*W+x;if(D>depth[i]+.00002)continue;
            a*=D/z[0];b*=D/z[1];c*=D/z[2];
            int u=int(floor(a*vs[0].u+b*vs[1].u+c*vs[2].u)),q=int(floor(a*vs[0].v+b*vs[1].v+c*vs[2].v));
            u=(u%t.w+t.w)%t.w;q=(q%t.h+t.h)%t.h;auto color=&t.rgb[4*(q*t.w+u)];
            if(!color[3])continue;V col=V{double(color[0]),double(color[1]),double(color[2])}*L;
            V p=xyz[0]*a+xyz[1]*b+xyz[2]*c;
            if(id==head[2]){double waterDepth=max(0.,(depth[i]-D)*.55);double alpha=.09+.55*(1-exp(-waterDepth*1.9));
              double ripple=.5+.5*sin(6*p.z+1.35*p.x+1.2*sin(p.x*2.3));double refl=pow(ripple,9.)*.12;
              col=rgb[i]*(1-alpha-refl)+V{50,115,124}*alpha+environment(norm({p.x-eye.x,eye.y-p.y,p.z-eye.z}))*refl;
            }else if((id<10 || id==head[2]+1) && p.y<64.62-(p.z-86)*.0625+.10){col=col*.78;}
            rgb[i]=col;depth[i]=D;
        }
    }
    ;
    for(int n=0;n<head[1];++n){
        Vertex tri[3];fread(tri,sizeof(Vertex),3,f);
        vector<Vertex> clipped;
        for(int j=0;j<3;++j){
            Vertex a=tri[j],b=tri[(j+1)%3];
            double za=dot(V{a.x,a.y,a.z}-eye,fw),zb=dot(V{b.x,b.y,b.z}-eye,fw);
            if(za>=.035)clipped.push_back(a);
            if((za>=.035)!=(zb>=.035)){
                float t=(.035-za)/(zb-za);
                clipped.push_back({a.x+t*(b.x-a.x),a.y+t*(b.y-a.y),a.z+t*(b.z-a.z),a.u+t*(b.u-a.u),a.v+t*(b.v-a.v),a.id});
            }
        }
        for(size_t j=1;j+1<clipped.size();++j){Vertex part[]={clipped[0],clipped[j],clipped[j+1]};draw(part);}
    }
    fclose(f);f=fopen(v[2],"wb");fprintf(f,"P6\n%d %d\n255\n",W,H);
    for(V c:rgb){unsigned char p[3];int j=0;for(double x:{c.x,c.y,c.z})p[j++]=clamp(x,0.,255.);fwrite(p,1,3,f);}fclose(f);
}
