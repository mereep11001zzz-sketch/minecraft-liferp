HEAD='#version 300 es\nprecision highp float;precision highp int;precision highp sampler2DArray;\n'
VERT=HEAD+"""
layout(location=0) in vec3 P;layout(location=1) in vec3 N;layout(location=2) in vec2 U;
layout(location=3) in float M;layout(location=4) in vec3 T;layout(location=5) in vec3 E;
uniform mat4 VP,L; out vec3 pos;out vec3 norm;out vec2 uv;flat out int mat;out vec3 tint;out vec3 extra;out vec4 lightp;
void main(){pos=P;norm=N;uv=U;mat=int(M+.1);tint=T;extra=E;lightp=L*vec4(P,1);gl_Position=VP*vec4(P,1);}
"""
COMMON="""
in vec3 pos;in vec3 norm;in vec2 uv;flat in int mat;in vec3 tint;in vec3 extra;in vec4 lightp;
uniform sampler2DArray atlas;uniform sampler2D shadows;uniform vec3 eye;uniform int cut;
uniform vec3 size; uniform vec3 sunDir;
float grain(vec2 v){return fract(sin(dot(v,vec2(113.41,173.75)))*43758.5453);}
bool outside(){return (pos.x<-.005||pos.x>size.x+.005||pos.z<-.005||pos.z>size.z+.005);}
float shadow(){
 vec3 p=lightp.xyz/lightp.w*.5+.5;
 if(p.x<0.0||p.z<0.||p.z>1.||p.y<0.||p.x>1.||p.y>1.)return 1.;
 float sum=0.;float eps=.00085+.00070*(1.-abs(norm.y));
 vec2 texel=1./vec2(textureSize(shadows,0));
 for(int i=-1;i<=1;++i)for(int j=-1;j<=1;++j)sum+=step(p.z-eps,texture(shadows,p.xy+vec2(i,j)*texel*1.12).r);
 return sum/9.;
}
"""
FRAG=HEAD+COMMON+"""
out vec4 col;
void main(){
 if(cut!=0 && outside())discard;
 vec4 surface=texture(atlas,vec3(uv,float(mat)));
 if(mat>=15){vec2 bins=max(vec2(1.),round(extra.xy*16.));vec2 coord=(floor(uv*bins)+.5)/bins;surface=textureGrad(atlas,vec3(coord,float(mat)),dFdx(uv),dFdy(uv));}
 if(surface.a<.42)discard;
 vec3 n=normalize(norm);
 if(mat>=1 && mat<=7 && n.y>0. && extra.x>0.){
   vec2 grid=floor(pos.xz*16.);float pix=grain(floor(grid/vec2(3.,2.)));
   float d=extra.x;float border=1.03+.17*sin(.84*pos.x+1.08*pos.z)+.085*sin(2.3*pos.z-.6*pos.x);
   if((mat==1 || mat==2 || mat==7) && d<1.78){
     float halo=border+.22*(pix-.5);
     int typ=d<halo?2:(mat==7?7:1);
     if(abs(d-halo)<.14 && pix>.56)typ=3;
     surface=texture(atlas,vec3(uv,float(typ)));
   }
   if(mat==3||mat==5){
    float k=extra.y;float seam=fract((pos.y+.17*pos.x-.09*pos.z)/2.1);
    float bias=.14*sin(.9*pos.z+.44*pos.x)+.07*sin(2.5*pos.z)+.10*(pix-.5);
    if(k>.04 && k<.96){int typ=k+bias>.49?5:3;surface=texture(atlas,vec3(uv,float(typ)));}
    if(mat==3&&extra.z>.72 && seam<.13 && pix>.25)surface=mix(surface,texture(atlas,vec3(uv,5)),.46);
   }
 }
 float lit=dot(n,sunDir);
 if(mat>=15){lit=.62+.21*abs(lit);}
 float sh=shadow(); float d=distance(eye,pos);
 float direct=.66+.38*max(lit,0.)+.085*max(n.y,0.);
 if(mat>=11&&mat<=13)direct+=.05;
 vec3 chrom=mix(vec3(.78,.84,.89),vec3(1.05,1.02,.96),sh);
 float intensity=mix(.85,1.,sh)*direct;
 if(mat==5){float strata=mod(floor(pos.y*16.),28.);if(strata<2.)intensity*=.91;}
 if(mat>=15){intensity*=mix(.72,1.04,clamp(1.-uv.y,0.,1.));}
 vec3 c=surface.rgb*tint*chrom*intensity;
 if(cut==0)c=mix(c,vec3(.68,.78,.78),clamp((d-40.)/165.,0.,.78));
 col=vec4(c,1.);
}
"""
DEPTH=HEAD+"""in vec2 uv;in vec3 extra;flat in int mat;uniform sampler2DArray atlas;void main(){vec2 coord=uv;if(mat>=15){vec2 bins=max(vec2(1.),round(extra.xy*16.));coord=(floor(uv*bins)+.5)/bins;}if(mat>=11&&textureGrad(atlas,vec3(coord,float(mat)),dFdx(uv),dFdy(uv)).a<.42)discard;}"""
WATER=HEAD+COMMON+"""
out vec4 col;

float patchHash(ivec2 tile) {
    uint a = uint(tile.x) * 2246822519u + uint(tile.y) * 3266489917u + 668265263u;
    a = (a ^ (a >> 15u)) * 2246822519u;
    return float(a ^ (a >> 13u)) / 4294967296.;
}

// Each short broken crest is painted on the 1/16 m pixel grid. Its long edge
// follows the saved local flow vector, including on the two sides of the rock.
float crest(vec2 pixel, vec2 flow, float depth) {
    const float tileWidth = 13.;
    ivec2 tile = ivec2(floor(pixel / tileWidth));
    vec2 across = vec2(flow.y, -flow.x);
    float chance = mat == 2 ? .76 : (mat == 3 ? .46 : (mat == 1 ? .13 : .28));
    float mark = 0.;
    // Neighbour checks allow marks to cross seed tiles without a visible grid seam.
    for (int row = -1; row <= 1; ++row) {
        for (int column = -1; column <= 1; ++column) {
            ivec2 cell = tile + ivec2(column,row);
            if (patchHash(cell) >= chance) continue;
            vec2 jitter = vec2(patchHash(cell + ivec2(9,17)), patchHash(cell + ivec2(49,3)));
            vec2 center = (vec2(cell) + .5) * tileWidth + (jitter - .5) * 8.;
            vec2 delta = pixel - center;
            float along = dot(delta, flow);
            float side = dot(delta, across);
            float variety = patchHash(cell + ivec2(7,31));
            float lengthPx = (mat == 2 ? 5.5 : 3.6) + 4.0 * variety;
            // A two-pixel shoulder becomes one at the downstream end.
            float halfWidth = along > lengthPx * .18 ? .52 : (mat == 2 ? .98 : .77);
            if (abs(along) <= lengthPx * .5 && abs(side) <= halfWidth) mark = 1.;
            if (mat == 2 && variety > .72 &&
                abs(along - 1.5) < 1.7 && abs(side + 2.2) < .58) mark = max(mark, .73);
        }
    }
    return mark * smoothstep(.035, .24, depth);
}

void main() {
    if (cut != 0 && outside()) discard;
    float depth = extra.x;
    if (depth <= .005) discard;
    float lit = shadow();
    vec2 flow = normalize(extra.yz);
    vec2 pixel = floor(pos.xz * 16.) + .5;
    float mark = crest(pixel, flow, depth);
    float k = mat == 2 ? .205 : (mat == 3 ? .13 : (mat == 1 ? .043 : .075));
    float fleck = k * mark;
    vec3 water = mix(vec3(.39,.66,.62), vec3(.18,.46,.50), clamp(depth*.8, 0., 1.));
    if (mat == 2) water = mix(water, vec3(.51,.72,.70), .12);
    water += vec3(fleck*.84, fleck*.92, fleck);
    float alpha = mix(.29,.81,clamp(depth*.82,0.,1.)) + .055 * mark;
    float grazing = pow(1.-clamp(normalize(eye-pos).y,0.,1.),4.);
    water = mix(water, vec3(.63,.77,.78), .24*grazing);
    col = vec4(water*mix(.79,1.02,lit), min(.91,alpha+.12*grazing));
}
"""
SKYV=HEAD+"""out vec2 ndc;void main(){vec2 p=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2));ndc=p*2.-1.;gl_Position=vec4(ndc,0.,1.);}"""
SKY=HEAD+"""in vec2 ndc;uniform vec3 front,right,up,eye;uniform float fy,aspect;uniform int cut;out vec4 col;
float hash(vec2 v){return fract(sin(dot(v,vec2(127.1,311.7)))*43758.5453);}
void main(){
 if(cut!=0){col=vec4(.93,.93,.875,1.);return;}
 vec3 dir=normalize(front+right*ndc.x*fy*aspect+up*ndc.y*fy);
 vec3 c=mix(vec3(.76,.84,.84),vec3(.40,.66,.83),clamp(dir.y*1.5+.16,0.,1.));
 if(dir.y>.012){float d=(149.-eye.y)/dir.y;vec2 p=floor((eye.xz+d*dir.xz)/1.5)*1.5;vec2 cell=floor(p/54.);
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){vec2 k=cell+vec2(i,j);float n=hash(k);if(n<.66)continue;
 vec2 q=p-k*54.-vec2(n*15.,n*19.);float a=step(0.,q.x)*step(q.x,12.+n*17.)*step(0.,q.y)*step(q.y,7.+n*6.);
 float b=step(-6.,q.x)*step(q.x,14.)*step(3.,q.y)*step(q.y,10.);
 if(a+b>.1)c=mix(c,vec3(.91,.93,.91),clamp((dir.y-.01)*4.1,0.,.88));}}
 col=vec4(c,1);
}"""
