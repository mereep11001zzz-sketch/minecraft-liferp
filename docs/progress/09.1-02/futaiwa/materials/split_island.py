"""Appearance of the single dry outcrop between the arms of Futaiwa's stream."""
ISLAND = """
// One long crown, two flanks and the two ends. The reference axes only set
// directions for incident light and texture. Fragment positions still come
// from the saved collision triangles; no fragment can extend a lip or a shore.
bool exposedSplitStone() {
    return mat==5 && pos.x>=61. && pos.x<=71. && pos.z>=71. && pos.z<=81.
           && pos.y > 70.-pos.z*.0625;
}
vec3 islandFace() {
    float center=65.38+.49*(pos.z-75.);
    float lateral = pos.x-center;
    vec3 e=normalize(vec3(.90,0.,-.44));   // Cross-stream, looking east.
    vec3 t=normalize(vec3(.44,0.,.90));    // The exposed stoss and lee ends.
    vec3 crown=normalize(vec3(-.07,1.,.04));
    vec3 east=normalize(e*.94+vec3(0,.70,0));
    vec3 west=normalize(-e*.91+vec3(0,.63,0));
    vec3 flank=lateral>0.?east:west;
    float side=smoothstep(.50,.63,abs(lateral)-.018*(pos.z-75.));
    vec3 n=normalize(mix(crown,flank,side));
    float capA=1.-smoothstep(72.25,72.47,pos.z+.19*lateral);
    float capB=smoothstep(78.49,78.88,pos.z-.37*lateral);
    vec3 endcap=normalize((capA>capB?-t:t)*.70+vec3(0,.90,0));
    return normalize(mix(n,endcap,max(capA,capB)*.86));
}
vec2 islandUV() {
    // Project a continuous rock bed along strike. The through-going band is
    // continuous even at a corner of the physical collision mesh.
    vec3 t=normalize(vec3(.44,-.045,.90));
    vec3 e=normalize(vec3(.90,0.,-.44));
    vec3 rel=pos-vec3(65.38,66.15,75.);
    float across=dot(rel,e);
    float v=across-.70*(rel.y-.40)*smoothstep(.30,1.03,across)
                  +.62*(rel.y-.40)*smoothstep(.30,1.03,-across);
    return vec2(dot(rel,t),v)*.25;
}
"""
def apply(fragment):
    marker='out vec4 col;'
    assert fragment.count(marker)==1
    result=fragment.replace(marker,ISLAND+'\n'+marker,1)
    start=' float lit=dot(n,sunDir);'
    assert result.count(start)==1
    result=result.replace(start,''' bool island=exposedSplitStone();
 if(island) {
     // The visible rock cover on this dry shelf shares a continuous mineral
     // pattern. Small incisions in that pattern do not create raised edges.
     n=islandFace();
     surface=texture(atlas,vec3(islandUV(),5.));
     soilInStone=false;
 }
'''+start,1)
    start=' float direct=.66'
    assert result.count(start)==1
    result=result.replace(start,''' if(island) {
     // Keep relief and true occlusion readable without painting each grid
     // riser as another near-black facet. The two large flanks carry form.
     sh=mix(.74,1.,stoneShadow());
 }
'''+start,1)
    old=' vec3 chrom=mix'
    assert result.count(old)==1
    return result.replace(old,''' if(island && abs(physicalNormal.y)<.02)direct*=.90;
'''+old,1)
