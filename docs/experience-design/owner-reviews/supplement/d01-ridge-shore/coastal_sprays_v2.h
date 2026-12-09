// Coastal canopy review. All geometry below begins on the saved primary limb.
// A fork carries two outer clusters and one shorter lateral cluster.
#pragma once
#include <cmath>

template<class V, class Limb, class Quad, class Rand>
void coastalSpray(V root, V tip, double width, double height, int id, int branch,
                  Limb limb, Quad quad, Rand random) {
    const V main = tip - root;
    const double heading = std::atan2(main.z, main.x);
    const int forks = branch == 11 ? 5 : 4 + (random(id,branch,43) > .67);
    for (int j = 0; j < forks; j++) {
        const double side = (j % 2 == 0) ? -1. : 1.;
        const double station = branch==11 ? .68+.32*j/(forks-1.) : .45+.53*(j+.35)/forks;
        const double az = branch==11 ? heading+6.28*j/forks : heading + side * (.38 + .90 * random(id, branch*9+j, 41));
        const double reach = width * (.48 + .46 * random(id, branch*9+j, 72));
        const V start = root + main * station;
        const V arm{std::cos(az)*reach, height*((branch==11?.48:.22)+.49*random(id,branch,j+35)), std::sin(az)*reach};
        const V bend = start + arm * .58;
        const V tip2 = bend + arm * .61 + V{0,-.12*height,0};
        limb(start,bend,.125);
        limb(bend,tip2,.0625);
        for (int k=0; k<4; k++) {
            const double spread = k==3 ? .08 : (k==0 ? -1.12 : (k==1?.94:-.48));
            const double a = az + spread;
            const V node = bend + (tip2-bend) * (.09+.29*k);
            const double span = width*(.58+.27*random(id,branch*11+j,62+k));
            const double roll = (k%2 ? .37 : -.43) + .26*(random(id,j+branch,21+k)-.5);
            const V axis{std::cos(a)*span, height*(.26+.38*random(id,branch+j,k+81)), std::sin(a)*span};
            const V across{-std::sin(a)*span*.48, roll*span*.32, std::cos(a)*span*.48};
            const V middle = node + axis*.60;
            const V outer = node + axis*1.14 + V{0,-height*(.14+.09*k),0};
            quad(node-across*.16,middle-across,middle+across,node+across*.16);
            quad(middle-across,outer-across*.43,outer+across*.43,middle+across);
        }
    }
}
