from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
OUT=Path(__file__).resolve().parent

def apply_atlas(layers,output=OUT):
    out=np.zeros((max(len(layers),40),64,64,4),'u1');out[:len(layers)]=layers
    for mat in [19,20]:
        im=Image.new('RGBA',(16,16),(0,0,0,0));d=ImageDraw.Draw(im)
        # Two angled stems per plane are visible together as a sparse inflorescence.
        for sx,sy,tx,ty in [(7,15,4,6),(8,15,10,3),(9,15,13,8)]:
            d.line((sx,sy,tx,ty),fill='#657841',width=1)
            d.line((sx,sy-1,tx+(2 if tx<8 else -2),ty+3),fill='#8b9c54',width=1)
            color='#ecce69' if mat==19 else '#dedfc9'
            d.rectangle((tx-1,ty-1,tx+1,ty),fill=color)
            d.point((tx,ty-2),fill='#f2d987' if mat==19 else '#e9e8d6')
            d.point((tx,ty+1),fill='#ae873b' if mat==19 else '#bfb897')
        out[mat]=np.array(im.resize((64,64),Image.Resampling.NEAREST))
    out[21,:,:,:]=[183,158,112,255];out[22,:,:,:]=[155,93,59,255]
    out[32:40]=np.load(Path(output)/'field-atlas.npy')
    return out

def apply_fragment(source):
    marker='out vec4 col;'
    assert source.count(marker)==1
    source=source.replace(marker,r'''
vec4 ecoRead(ivec2 p,int base){
    p=clamp(p,ivec2(0),ivec2(111,127));
    return texelFetch(atlas,ivec3(p % 64,base+p.x/64+2*(p.y/64)),0);
}
vec4 ecoInterp(vec2 pos2,int base){
    vec2 q=pos2-.5;ivec2 p=ivec2(floor(q));vec2 t=fract(q);
    return mix(mix(ecoRead(p,base),ecoRead(p+ivec2(1,0),base),t.x),
               mix(ecoRead(p+ivec2(0,1),base),ecoRead(p+ivec2(1,1),base),t.x),t.y);
}
float ecoHash3(ivec3 p){
    uint k=uint(p.x)*374761393u+uint(p.y)*668265263u+uint(p.z)*2246822519u+173u;
    k=(k^(k>>13u))*1274126177u;k=k^(k>>16u);return float(k)/4294967295.;
}
float ecoStone(vec3 p){
    ivec3 i=ivec3(floor(p));vec3 w=smoothstep(vec3(0.),vec3(1.),fract(p));
    vec4 row;
    for(int s=0;s<4;s++){
      ivec3 d=ivec3(0,s%2,s/2);
      row[s]=mix(ecoHash3(i+d),ecoHash3(i+d+ivec3(1,0,0)),w.x);
    }
    return mix(mix(row.x,row.y,w.y),mix(row.z,row.w,w.y),w.z);
}
float ecoNoise(vec2 p){
    ivec2 i=ivec2(floor(p));vec2 t=smoothstep(0.,1.,fract(p));
    uint k=uint(i.x)*1664525u+uint(i.y)*1013904223u+71u;
    vec4 a=vec4(0);
    for(int s=0;s<4;s++){uint j=k+uint(s%2)*1664525u+uint(s/2)*1013904223u;
        j=(j^(j>>16u))*2246822519u;j=j^(j>>13u);a[s]=float(j)/4294967295.;}
    return mix(mix(a.x,a.y,t.x),mix(a.z,a.w,t.x),t.y);
}
'''+marker)
    hook='float lit=dot(n,sunDir);'
    assert source.count(hook)==1
    return source.replace(hook,r'''
 if(pos.x>=0. && pos.x<112. && pos.z>=0. && pos.z<128. && (mat==5 || mat==1 || mat==7 || mat==6 || mat==3)){
    // On a vertical cell boundary sample slightly towards the supporting block.
    vec2 p=pos.xz-.026*physicalNormal.xz;vec4 field=ecoInterp(p,32);
    vec4 bed=ecoRead(ivec2(floor(p)),36);
    // Original row-wise grade, including the steeper reach.
    float waterY=bed.r*255.+bed.g-(fract(p.y)-.5)*bed.a*255./256.;
    bool emerged=bed.r<.003 || pos.y>waterY+.035;
    if(mat==5 && !soilInStone && emerged){
      vec3 px=(floor(pos*16.)+.5)/16.;
      float moisture=field.r;float lich=field.g;
      // World-space 3D coordinates preserve island shapes on a steep face as well as a horizontal bed.
      // Dampness sets occupied area; the parent texture stays visible between cushions and inside their edges.
      float p1=ecoStone(px*1.28+vec3(3.4,1.6,-4.));
      float p2=ecoStone(px*3.26+vec3(-8.3,4.,1.7));
      float detail=ecoStone(px*6.15+vec3(5.,-3.6,2.));
      float island=.54*p1+.33*p2+.13*detail;
      float edge=.686-.162*moisture;
      float mossMask=smoothstep(edge-.012,edge+.019,island)*smoothstep(.18,.54,moisture);
      // Attached lichen colonies are compact, much smaller and more neutral than a moss cushion.
      float cr=ecoStone(px*5.35+vec3(-3.6,8.2,4.1));
      float grouping=ecoStone(px*1.13+vec3(9.8,-6.4,3.6));
      float lmask=step(.67,cr)*step(.59-.17*lich,grouping)*smoothstep(.22,.65,lich);
      vec3 grey=cr>.76?vec3(.77,.76,.69):vec3(.66,.67,.60);
      surface.rgb=mix(surface.rgb,grey,.77*lmask);
      vec3 mossCol=detail>.65?vec3(.41,.46,.30):(detail<.34?vec3(.27,.34,.24):vec3(.33,.40,.26));
      float pigment=(island>edge+.042?.76:.58);
      surface.rgb=mix(surface.rgb,mossCol,mossMask*pigment);
      vec4 local=ecoRead(ivec2(floor(p)),32);
      if(local.b>.31 && physicalNormal.y>.46){
        vec2 f=fract(p);int dir=int(round(bed.b*255./64.));
        float edge=dir==0?f.x:(dir==1?1.-f.x:(dir==2?f.y:1.-f.y));
        float along=dir<2?f.y:f.x;
        float slit=abs(edge-(.13+.055*floor(4.*along)/3.));
        float seam=(1.-smoothstep(.055,.15,slit))*smoothstep(.04,.26,along)*(1.-smoothstep(.78,.99,along));
        surface.rgb=mix(surface.rgb,texture(atlas,vec3(uv,3.)).rgb,seam*.83);
      }
    }
    if ((mat==1 || mat==7 || mat==3 || mat==6) && extra.x>2.5 && emerged && n.y>.50){
      vec2 fp=(floor(pos.xz*16.)+.5)/16.;
      float duff=step(.79-.17*field.a,ecoNoise(fp*2.1))*step(.60,ecoNoise(fp*6.));
      surface.rgb=mix(surface.rgb,vec3(.46,.36,.23),smoothstep(.38,.74,field.a)*duff*.48);
    }
 }
 '''+hook)
