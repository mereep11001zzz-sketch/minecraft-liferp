

def gravel_fragment(source):
    """On this apron distribute the archived fine earth amongst fixed-size gravel texels."""
    hook='float lit=dot(n,sunDir);'
    if source.count(hook)!=1: raise ValueError('Expected the archived material shader')
    return source.replace(hook, """
 // Existing 1/16 m palette elements; never displace a terrain or water vertex.
 if ((mat==1||mat==2||mat==4||mat==7||mat==6) && n.y>.45
       && pos.x>60.9 && pos.x<64.75 && pos.z>82.5 && pos.z<91.1) {
    vec2 q=(floor(pos.xz*16.)+.5)/16.;
    float strength=smoothstep(82.5,83.2,q.y)*(1.-smoothstep(90.1,91.1,q.y))*
                   smoothstep(60.9,61.4,q.x)*(1.-smoothstep(64.0,64.75,q.x));
    float routeEnd=exp(-pow((q.y-86.45)/1.08,2.));
    float edgeX=62.94+.43*sin((q.y-83.)*1.06)+.17*sin((q.y-84.)*2.12)-routeEnd*.65;
    float chips=grain(floor(q*vec2(6.,8.)));
    float d=q.x-edgeX+.20*(grain(floor(q*2.3))-.5)+.10*sin(q.y*4.1+q.x*1.2);
    float routeWidth=1.03+.17*sin(.84*q.x+1.08*q.y)+.085*sin(2.3*q.y-.6*q.x);
    bool track=extra.x<routeWidth+.18*(grain(floor(q*vec2(6.,8.)))-.5);
    vec4 shoulder=texture(atlas,vec3(uv,float(track?2:(mat==6?6:7))));
    vec4 grit=texture(atlas,vec3(uv,4.));
    vec4 earth=texture(atlas,vec3(uv,float(track?2:3)));
    vec4 subsoil=mix(shoulder,earth,smoothstep(-1.,-.24,d+.25*(chips-.5))*.80);
    float chance=smoothstep(-.69,.60,d);
    float pebble=smoothstep(chips-.08,chips+.08,chance);
    vec4 mixed=mix(subsoil,grit,pebble);
    surface=mix(surface,mixed,strength);
 }
 if (mat==4 && n.y>.45 && pos.x>61. && pos.x<69. && pos.z>79.5 && pos.z<92.) {
   vec2 q=(floor(pos.xz*16.)+.5)/16.;
   float localWaterY=64.625-(pos.z-86.)/16.;
   float heightAbove=pos.y-localWaterY;
   if(heightAbove>.006) {
      // Two pockets protected by the curve of the bank. Silty gaps between stones,
      // small tongues of gravel in the margins, no halo at individual plant roots.
      vec2 p=q-vec2(64.13,81.43);
      float up=length(vec2((p.x-.42*p.y)/1.51,p.y/.87));
      p=q-vec2(66.89,89.04);
      float lower=length(vec2((p.x+.75*p.y)/.73,p.y/1.39));
      float borderNoise=.23*(grain(floor(q*4.))-.5)+.16*sin(q.y*4.8+q.x*3.1)+.11*sin(q.x*6.-q.y*1.8);
      float sediment=1.-smoothstep(.60,1.10,min(up,lower)+borderNoise);
      sediment*=smoothstep(.006,.055,heightAbove);
      // Fine, warm mixed gravel continues the last steps of the dirt approach.
      // No hard perimeter, identical texel pitch, and original pebbles remain exposed.
      vec2 g=q-vec2(65.38,86.40);
      float tread=length(vec2(g.x/2.72,(g.y-.12*g.x)/(.72+.19*clamp(g.x+1.,0.,2.))));
      float treadCover=(1.-smoothstep(.69,1.16,tread+borderNoise))*smoothstep(.055,.16,heightAbove);
      float gap=grain(floor(q*vec2(6.8,8.)));
      float coarse=step(.79,gap);
      vec4 fines=texture(atlas,vec3(uv,3.));
      vec4 silt=texture(atlas,vec3(uv,6.));
      surface=mix(surface,fines,treadCover*(.12+.14*gap)*(1.-coarse));
      surface=mix(surface,silt,sediment*(.62+.26*gap)*(1.-.58*coarse));
   }
 }
 """+hook)
