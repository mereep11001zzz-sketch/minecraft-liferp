// Measure the snow depth field, visible surface and exposure on the saved scene.
#define main nature_plate_main
#include "nature.cpp"
#undef main

struct Probe {const char* id; double x,z;};
const Probe probes[] = {
    {"seam_minus",-5.8125,-11.0625}, {"seam_edge",-5.8125,-11.0},
    {"seam_plus",-5.8125,-10.9375}, {"open",screenX,screenZ-.85}, {"lee",screenX,screenZ+.85}
};

int main(int argc, char** argv) {
    if (argc != 4) return 2;
    land=Inlet; mode=argv[1]; view=argv[2]; setup();
    terrain(); envObjects(); tracers(); trialSnow(); build(0,tri.size());
    Cam cam=camera(); double half=tan(cam.fov*TAU/720.);
    cout << setprecision(10);
    cout << "id,x,z,bed_m,material,roof,within_water,kernel_delta_mm,applied_gust_delta_mm,depth_field_mm,visible_material,visible_height_mm,screen_x_px,screen_y_px\n";
    for (const auto& p : probes) {
        double bed=renderedBed(p.x,p.z);
        double x=floor(2*p.x)/2, z=floor(2*p.z)/2;
        double mid=(surface(x,z)+surface(x+.5,z)+surface(x,z+.5)+surface(x+.5,z+.5))*.25;
        int mat=soil(x+.25,z+.25,mid);
        // Vertical query from above returns the actual top-most rendered triangle material.
        Hit hit; cast(0,{p.x,30,p.z},{0,-1,0},{1e30,-1,1e30},hit);
        if(hit.i<0) return 3;
        double top=30-hit.t;
        V delta=V{p.x,top,p.z}-cam.eye;
        double depth=dot(delta,cam.fwd);
        cout<<p.id<<","<<p.x<<","<<p.z<<","<<bed<<","<<mat<<","<<shelter(p.x,p.z)
            <<","<<(bed<w.level+.05)<<","<<transport(p.x,p.z)*1000<<","<<(mode=="after"&&view=="test"?transport(p.x,p.z)*1000:0)<<","<<snowAmount(p.x,p.z)*1000
            <<","<<tri[hit.i].m<<","<<(top-bed)*1000<<","
            <<W/2.*(1+dot(delta,cam.right)/depth/half)<<","<<H/2.-W/2.*dot(delta,cam.up)/depth/half<<"\n";
    }
    ofstream profile(argv[3]); profile<<"z_m,field_mm\n";
    for(int i=0;i<=400;++i){double z=-11.+i*.01;profile<<z<<","<<snowAmount(screenX,z)*1000<<"\n";}
    double gain=0,loss=0;int excluded=0;
    for (int i=0;i<210;++i) for (int j=0;j<400;++j) {
        double x=screenX-1.05+(i+.5)*.01,z=screenZ-2+(j+.5)*.01;
        double change=transport(x,z);
        gain+=max(0.,change)*.0001;loss-=min(0.,change)*.0001;
        if(change!=0 && (shelter(x,z)||renderedBed(x,z)<w.level+.05)) ++excluded;
    }
    cerr<<setprecision(10)<<gain<<","<<loss<<","<<excluded<<"\n";
    return excluded || abs(gain-loss)>1e-10;
}
