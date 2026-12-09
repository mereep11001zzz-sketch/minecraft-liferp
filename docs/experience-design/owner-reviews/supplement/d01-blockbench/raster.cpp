/* Fixed-light design rasterizer. Triangle geometry, UV and alpha are the source. */
#include <cmath>
#include <algorithm>
#include <cstdint>
#include <vector>
#include <cstring>
struct P {float v[15];};
struct A {P p; float u,v,z;};
extern "C" void draw(float *verts,int n,unsigned char*atlas,int width,int height,
  double*camera,float*fdepth,short*materials,unsigned char*colors,int mode,unsigned char*old_field){
 float focal=camera[12]; double *eye=camera,*r=camera+3,*up=camera+6,*fw=camera+9;
 std::vector<A> poly,clipped;poly.reserve(4);clipped.reserve(5);
 auto proj=[&](P p){float d[]={float(p.v[0]-eye[0]),float(p.v[1]-eye[1]),float(p.v[2]-eye[2])};
  return A{p,float(d[0]*r[0]+d[1]*r[1]+d[2]*r[2]),float(d[0]*up[0]+d[1]*up[1]+d[2]*up[2]),float(d[0]*fw[0]+d[1]*fw[1]+d[2]*fw[2])};};
 for(int k=0;k<n;k+=3){
  poly.clear();clipped.clear();for(int i=0;i<3;i++){P p;memcpy(p.v,verts+(k+i)*15,sizeof(p.v));poly.push_back(proj(p));}
  for(int i=0;i<3;i++){A a=poly[i],b=poly[(i+1)%3];bool keep=a.z>.06,bkeep=b.z>.06;if(keep)clipped.push_back(a);
   if(keep!=bkeep){float t=(.06f-a.z)/(b.z-a.z);P p;for(int j=0;j<15;j++)p.v[j]=a.p.v[j]+(b.p.v[j]-a.p.v[j])*t;clipped.push_back(proj(p));}
  }
  if(clipped.size()<3)continue;
  for(size_t j=1;j+1<clipped.size();j++){
   A a=clipped[0],b=clipped[j],c=clipped[j+1];int m=int(a.p.v[8]+.1f);
   float az=1/a.z,bz=1/b.z,cz=1/c.z;
   float ax=width*.5+a.u*az*focal,ay=height*.5-a.v*az*focal,bx=width*.5+b.u*bz*focal,by=height*.5-b.v*bz*focal,cx=width*.5+c.u*cz*focal,cy=height*.5-c.v*cz*focal;
   if(camera[13]>0){float sc=camera[13];ax=width*.5+a.u*sc;bx=width*.5+b.u*sc;cx=width*.5+c.u*sc;ay=height*.5-a.v*sc;by=height*.5-b.v*sc;cy=height*.5-c.v*sc;}
   float dd=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy);if(fabsf(dd)<1e-7)continue;
   int x0=std::max(0,(int)floorf(std::min({ax,bx,cx}))),x1=std::min(width-1,(int)ceilf(std::max({ax,bx,cx}))),y0=std::max(0,(int)floorf(std::min({ay,by,cy}))),y1=std::min(height-1,(int)ceilf(std::max({ay,by,cy})));
   float sun=std::max(.0f,-.31f*a.p.v[3]+.79f*a.p.v[4]-.41f*a.p.v[5]);
   float ndl=.59+sun*.46f;
   for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
    float l=((by-cy)*(x+.5f-cx)+(cx-bx)*(y+.5f-cy))/dd,jj=((cy-ay)*(x+.5f-cx)+(ax-cx)*(y+.5f-cy))/dd,kk=1-l-jj;if(l<0||jj<0||kk<0)continue;
    float t0=l*az,t1=jj*bz,t2=kk*cz,iv=t0+t1+t2;int o=y*width+x;if(iv<fdepth[o])continue;float z=1/iv;
    auto attr=[&](int v){return (a.p.v[v]*t0+b.p.v[v]*t1+c.p.v[v]*t2)*z;};
    int tx=((int)floorf(attr(6)*256))&255,ty=((int)floorf(attr(7)*256))&255;
    int sample_m=m;
    if(a.p.v[12]>.5f && a.p.v[4]>.1f && old_field){
      float px=attr(0),pz=attr(2);
      if(px>62.f && px<90.f && pz>102.f && pz<128.f)
        sample_m=old_field[int(pz*16)*1792+int(px*16)];
    }
    const unsigned char*tex=atlas+((sample_m*256+ty)*256+tx)*4;if(tex[3]<106)continue;
    float pixel_sun=sun;
    if(a.p.v[14]>.5f){
      float nx=attr(3),ny=attr(4),nz=attr(5);
      float length=std::sqrt(nx*nx+ny*ny+nz*nz);
      pixel_sun=std::max(.0f,(-.31f*nx+.79f*ny-.41f*nz)/std::max(length,1e-8f));
    }
    float pixel_light=.59f+.46f*pixel_sun;
    float fog=0.f; // Review: no atmospheric concealment of geometry or texture.
    float fogcol[]={176,192,183};
    for(int ch=0;ch<3;ch++){
       float base=(mode==1 ? 192.f : tex[ch]*attr(9+ch))*pixel_light;
       colors[3*o+ch]=std::clamp(int(base*(1-fog)+fogcol[ch]*fog),0,255);
    }
    materials[o]=m;fdepth[o]=iv;
   }
  }
 }
}
