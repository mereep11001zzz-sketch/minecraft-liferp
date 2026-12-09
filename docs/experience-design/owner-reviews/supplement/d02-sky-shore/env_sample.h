// World-space environment lookup from sky.py at the shared daylight clock phase.
#include <fstream>
static std::vector<unsigned char> skyPixels(1024*512*3), groundShade(256*256);
void readEnvironment(){
    std::ifstream("sky.rgb",std::ios::binary).read((char*)skyPixels.data(),skyPixels.size());
    std::ifstream("light.gray",std::ios::binary).read((char*)groundShade.data(),groundShade.size());
}
V sky(V dir){
    double az=std::atan2(dir.x,dir.z),el=std::asin(cl(dir.y,-1,1));const double pi=3.1415926535898;
    int x=int((az/(2*pi)+.5)*1024)%1024, y=int(cl((.5-el/pi)*512,0,511));
    int i=(x+1024*y)*3;return V{double(skyPixels[i]),double(skyPixels[i+1]),double(skyPixels[i+2])};
}
double groundCloud(V p){
    int x=int(cl((p.x+40)*2,0,255)),z=int(cl((p.z+28)*2,0,255));return groundShade[z*256+x]/255.;
}
