// Design illustration only. Uses the inlet's saved ground triangles and camera.
#define main original_review_main
#include "nature.cpp"
#undef main

const pair<double, double> stations[] = {
    {.120, 3.750}, {-.257, 3.329}, {-.228, 2.740}, {-.605, 2.319},
    {-.575, 1.731}, {-.952, 1.310}, {-.923, .721}, {-1.300, .300}
};
const V along = unit({-1.42, 0., -3.45});
const V across{-along.z, 0., along.x};

V surfacePoint(int station, double forward, double side, double height) {
    auto [x,z] = stations[station];
    x += along.x * forward + across.x * side;
    z += along.z * forward + across.z * side;
    return {x, renderedBed(x,z) + height, z};
}

void shoe(int station) {
    // 24 cm long, max. width 10 cm; the tapered rim follows the local ground.
    const vector<pair<double,double>> outline = {
        {-.120,-.032}, {-.109,-.043}, {-.025,-.050}, {.078,-.050},
        {.120,-.027}, {.120,.027}, {.078,.050}, {-.030,.044}, {-.120,.032}
    };
    vector<V> sole, welt, toeTop;
    for(auto [front,side]:outline){
        sole.push_back(surfacePoint(station,front,side,0.));
        welt.push_back(surfacePoint(station,front,side,.014));
        toeTop.push_back(surfacePoint(station,.93*front,.92*side,front>.075?.052:.074));
    }
    int upper = station % 2 ? MARKWHITE : MARKRED;
    for(size_t i=0;i<outline.size();i++){
        size_t j=(i+1)%outline.size();
        quad(sole[i],sole[j],welt[j],welt[i],DARKSTONE);
        quad(welt[i],welt[j],toeTop[j],toeTop[i],upper);
        face(toeTop[i],toeTop[j],surfacePoint(station,-.020,0.,.095),upper);
    }
}

int main(int argc, char** argv) {
    if(argc!=3) return 2;
    env="inlet"; mode="clearbed"; view="route1"; land=Inlet;
    setup();
    if(string(argv[1])=="measure"){
        ofstream file(argv[2]);
        file<<"order,foot,x_m,z_m,centre_y_m,heel_y_m,toe_y_m,lowest_sample_y_m,highest_sample_y_m\n";
        file<<fixed<<setprecision(6);
        for(int i=0;i<8;i++){
            V centre=surfacePoint(i,0.,0.,0.);
            double lo=centre.y,hi=centre.y;
            for(int f=-4;f<=4;f++) for(int s=-2;s<=2;s++){
                V sample=surfacePoint(i,.030*f,.025*s,0.);
                lo=min(lo,sample.y); hi=max(hi,sample.y);
            }
            file<<i+1<<","<<(i%2?"left":"right")<<","<<centre.x<<","<<centre.z<<","<<centre.y<<","
                <<surfacePoint(i,-.120,0.,0.).y<<","<<surfacePoint(i,.120,0.,0.).y<<","<<lo<<","<<hi<<"\n";
        }
        return 0;
    }
    int newest=stoi(argv[1])-1;
    if(newest<0||newest>7) return 2;
    terrain(); envObjects(); tracers(); testLedge();
    if(newest>0) shoe(newest-1);
    shoe(newest);
    build(0,tri.size()); draw(argv[2]);
    return 0;
}
