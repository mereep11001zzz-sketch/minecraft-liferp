"""Explicitly authored branching plans. Running replaces architecture.json only."""
import json, hashlib
from pathlib import Path
import numpy as np
P=Path(__file__).resolve().parent
S={}
def stem(id,a,b,w):return {'id':id,'start':a,'end':b,'width':w}
def limb(id,parent,t,b,w=.1875,leaf=True):return {'id':id,'parent':parent,'t':t,'end':b,'width':w,'leaf':leaf}
def roots(branches,parent,width=.1875):
 for j,end in enumerate([[-.75,-.125,.25],[.5,-.125,.625],[.375,-.125,-.625]]):branches.append(limb('root-'+str(j),parent,.025,end,width,False))
def twigs(branches,kind):
 # Existing primary ends and nonidentical secondary forks stay explicit in the saved JSON.
 arms=[b for b in branches if b.get('leaf')]
 for i,a in enumerate(arms):
  if i%3==2:continue
  e=np.array(a['end'],float)
  off=np.array([(-1 if i%2 else 1)*(.55 if kind=='alder' else .6875),.3125 if kind=='alder' else .125,(-1 if i%3 else 1)*.5])
  branches.append(limb(a['id']+'-fork',a['id'],.70,(e+off).tolist(),.0625,True))
 for i,a in enumerate(arms):
  if i%4==1:
   e=np.array(a['end'],float);off=np.array([-.375,.4375,.4375])
   branches.append(limb(a['id']+'-upfork',a['id'],.88,(e+off).tolist(),.0625,True))
def add(name,material,branches,mass,**kw):
 if name!='shrub':twigs(branches,material)
 S[name]={'material':material,'mass_dimensions':mass,'branches':branches,**kw}
# Ridge adult: tall trunk, one empty crown sector, unequal diagonal scaffolds.
origin=[76.5,77.9375,121.5]
ring=json.loads((P.parents[5]/'docs/progress/09.1-02/futaiwa/foot/wood/model/interval.json').read_text())['top']
start=(np.mean(ring,axis=0)-origin).tolist()
b=[stem('J-adapter',start,[.01,1.5,-.0115],.875),limb('main-trunk','J-adapter',1.0,[.01,6.6,-.0115],.875,False),limb('leader','main-trunk',.97,[-.05,9.0,-.0115],.4375,True)]
for i,(t,end,w) in enumerate([(.48,[-2.65,4.5,-.8],.3125),(.55,[2.1,4.6,1.4],.25),(.63,[-.8,5.2,2.55],.25),(.77,[2.6,6.2,-1.7],.25),(.86,[-1.9,6.9,-2.2],.1875),(.94,[-1.4,7.5,1.2],.1875)]):b.append(limb('crown-'+str(i),'main-trunk',t,end,w))
add('ridge-pine','pine',b,[1.25,.625,1.125],world_origin_m=origin,source_note='Only adopted J root is invariant; upper adult is a new design.')
# Young / forest pine: three branch-count, stem and crown-opening alternatives.
plans=[
 ([0,5.25,0],[(.35,[-1.55,2.1,.4]),(.43,[1.25,2.45,1.0]),(.52,[.7,3.05,-1.25]),(.64,[-1.1,3.7,-.8]),(.77,[.8,4.15,.75]),(.87,[-.7,4.7,.15])]),
 ([.1875,6.5,-.125],[(.30,[1.8,2.6,-.4]),(.43,[-1.6,3.2,1.25]),(.52,[-.7,3.8,-1.6]),(.62,[1.35,4.45,1.2]),(.73,[-1.4,5.15,-.4]),(.84,[.65,5.75,-.75]),(.92,[-.5,6.25,.5])]),
 ([-.125,4.75,.1875],[(.42,[-1.25,2.5,-.65]),(.50,[1.2,2.9,.85]),(.69,[-.8,3.65,1.15]),(.79,[.75,4.1,-.9]),(.93,[-.45,4.65,-.35])])]
for variant,(tip,arms) in zip(['a','b','c'],plans):
 b=[stem('stem',[0,-.1875,0],tip,.3125 if variant!='b' else .375)]
 roots(b,'stem',.125)
 for i,(t,end) in enumerate(arms):b.append(limb('limb-'+str(i),'stem',t,end,.125 if i<3 else .0625))
 b.append(limb('top-spray','stem',.96,[tip[0],tip[1]+.3125,tip[2]],.0625))
 add('young-pine-'+variant,'pine',b,[.875,.5,.875],comparison_reference='../../d01/T043-010-crown.bbmodel',comparison_reference_sha256='54b43f12cd92257281689f0cc6d8620d0db3e2ee28885835efb9954e5eb9f7e0',source_note='Reference for crown thickness and sky openings only. New skeleton; not an adopted tree.')
# Alder: fork height and relative leaders vary; never rescale one tree.
alder_plans=[
 (1.15,[[-1.05,5.75,.15],[1.35,5.1,.75]],[(0,.48,[-2.0,3.8,-.9]),(0,.75,[-1.8,5.25,1.1]),(1,.40,[2.2,3.7,.3]),(1,.75,[1.45,5.0,-1.2]),(0,.9,[-.25,6.2,-.4])]),
 (1.75,[[-.8,6.9,-.65],[1.25,5.9,.5]],[(0,.35,[-2.1,4.35,-1.3]),(0,.7,[-1.7,6.1,.8]),(1,.5,[2.35,4.8,1.7]),(1,.8,[2.0,5.8,-.85]),(1,.92,[.5,6.5,1.2]),(0,.94,[-.4,7.2,-1.0])]),
 (.85,[[-1.55,4.75,.6],[.9,4.9,-.8]],[(0,.5,[-2.35,3.6,1.3]),(0,.8,[-2.1,4.8,-.6]),(1,.4,[1.8,3.3,-1.5]),(1,.77,[1.4,4.6,.5])])]
for variant,(fork,tops,arms) in zip(['a','b','c'],alder_plans):
 b=[stem('bole',[0,-.1875,0],[0,fork+.125,0],.5)]
 roots(b,'bole',.1875)
 b.extend([limb('fork-left','bole',.86,tops[0],.3125),limb('fork-right','bole',.8,tops[1],.25)])
 for i,(forkid,t,end) in enumerate(arms):b.append(limb('bough-'+str(i),'fork-left' if forkid==0 else 'fork-right',t,end,.1875 if i<2 else .125))
 add('alder-bank-'+variant,'alder',b,[1.0,.875,1.125],source_note='Distinct leader topology, branch count and asymmetric bank-light opening.')
# Wind-shaped pine: -X is landward. Three different low frames rather than rotated copies.
coast_plans=[
 ([-1.35,3.35,.1],[(-.55,[-2.65,3.45,-1.1]),(-.72,[-3.9,4.0,.75]),(-.85,[-2.8,4.3,1.7])]),
 ([-2.0,4.0,-.45],[(-.42,[-2.4,2.95,1.5]),(-.61,[-4.45,3.7,-1.5]),(-.78,[-3.65,4.7,.8]),(-.9,[-4.6,4.3,-.3])]),
 ([-.8,2.9,.45],[(-.5,[-2.1,3.15,-1.5]),(-.68,[-3.1,3.65,.5]),(-.86,[-1.85,4.0,1.7])])]
for variant,(tip,arms) in zip(['a','b','c'],coast_plans):
 b=[stem('wind-bole',[0,-.1875,0],tip,.5625 if variant!='b' else .625)]
 roots(b,'wind-bole',.1875)
 for i,(t,end) in enumerate(arms):b.append(limb('leeward-'+str(i),'wind-bole',abs(t),end,.25 if i<2 else .1875))
 b.append(limb('short-seaward','wind-bole',.35,[.625,1.95,-.35],.1875,False))
 b.append(limb('crown-tip','wind-bole',.94,[tip[0]-.75,tip[1]+.75,tip[2]+.25],.1875))
 add('coast-pine-'+variant,'coast',b,[1.125,.625,1.0],landward_axis=[-1,0,0],source_note='Low wind-shaped crown; unequal leeward boughs, dead short seaward limb.')
# Understory: leaf hull stays low, multiple exposed stems with open gaps.
b=[stem('base',[0,-.125,0],[0,.3125,0],.125)]
for i,end in enumerate([[-.3125,.625,.125],[.3125,.75,.2],[.125,.5,-.375],[-.125,.875,-.125]]):b.append(limb('shoot-'+str(i),'base',.6+.1*(i%3),end,.0625))
add('shrub','alder',b,[.5,.375,.5],source_note='Forest-edge shrub: four unequal stems, open ground beneath, not a tree scaled down.')
out={'version':'D01-BB-1','units':'m; X east Y up Z south','editing':'Adjust branches independently; preserve parent ids and accepted J root. Leaves A/B share exact branch geometry.','specimens':S}
(P/'architecture.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(len(S),'architectures')
