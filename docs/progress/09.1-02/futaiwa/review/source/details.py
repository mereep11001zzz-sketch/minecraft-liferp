"""Editable, local-coordinate construction coupons, in metres."""
import math
import numpy as np
from PIL import Image
from model import Model

def log_sections(mesh,repaired):
    # Modelling coupon, not a surveyed position of the reported log.
    centers = [(-1.45,.38,.06),(-.10,.41,.03),(1.43,.32,-.13)]
    ring = np.array([[0,-.19,-.23],[0,.19,-.23],[0,.19,.23],[0,-.19,.23]])
    rings = [ring + c for c in centers]
    for section in range(2):
        a,b = rings[section].copy(),rings[section+1].copy()
        if not repaired:
            if section==0:
                b[:,0] -= .055
            else:
                a[:,0] += .055
        for i in range(4):
            j = (i+1)%4
            mesh.face([a[i],a[j],b[j],b[i]],233)
        if section==0:
            mesh.face(a,231)
        if section==1:
            mesh.face(b,231)
    # An intentional open fork at the broken end is local to two splinters.
    for side in [-1,1]:
        mesh.prism([1.39,.32,side*.13-.13],[1.64,.35,side*.16-.13],.15,.06,231)
    mesh.prism([-.73,.52,.05],[-.93,.88,.12],.18,.09,9)

def blades(mesh,x,z,h,count,bearing=0.,seedhead=False):
    for i in range(count):
        t = math.radians(bearing+i*127)
        u = np.array([math.cos(t),0.,math.sin(t)])
        v = np.array([-u[2],0.,u[0]])
        foot = np.array([x,.008,z])
        tip = foot+u*h*(.22+i*.055)+[0,h*(1-i*.045),0]
        mesh.face([foot-v*.022,foot+v*.022,tip+v*.009,tip-v*.009],205)
    if seedhead:
        mesh.prism(foot,foot+[.03,h*1.2,0],.018,.011,206)
        mesh.quad(foot+[.035,h*1.13,0],[.032,0,0],[.012,.08,0],208)

def flora(mesh,repaired):
    # The same plant centres in both columns. Stages drive the silhouettes.
    for i,(x,z,h) in enumerate([(-.37,.19,.15),(-.19,.08,.20),(.18,-.05,.31),
                                  (.32,.06,.32),(.45,-.14,.44),(.55,.18,.43),(.77,-.10,.48)]):
        blades(mesh,x,z,h if repaired else .33,2+i%4 if repaired else 3,
               i*53 if repaired else 0, repaired and i in (4,6))
    for i,(x,z) in enumerate([(.30,-.23),(.59,-.14),(.78,-.29)]):
        h = (.29,.42,.51)[i] if repaired else .43
        mesh.prism([x,0,z],[x,h,z],.018,.014,206)
        if repaired and i==0:
            mesh.prism([x,h,z],[x,h+.05,z],.052,.04,214)
        else:
            for t in range(4):
                a = t*math.pi*.5
                c = [x+.049*math.cos(a),h+.015,z+.049*math.sin(a)]
                mesh.quad(c,[.034,0,0],[0,.011,.034],212)
    # One stem supports one cap. The gills are a swatch on its underside.
    for x,z,h in [(-.93,.06,.18),(-.78,-.03,.13)]:
        mesh.prism([x,0,z],[x,h,z],.038,.043,226)
        mesh.prism([x,h-.02,z],[x,h+.045,z],h*1.22,h*.79,225,25,.84)
    for i in range(8):
        x,z = -.80+i*.085,.38+.035*math.sin(i*2)
        mesh.quad([x,.012,z],[.034,0,.018],[-.016,0,.035],188)

def coupon(kind,repaired):
    mesh = Model()
    if kind=='log':
        mesh.quad([0,0,0],[2.3,0,0],[0,0,1.3],1)
        log_sections(mesh,repaired)
    else:
        mesh.quad([-.99,0,0],[.99,0,0],[0,0,.85],2)
        mesh.quad([.99,0,0],[.99,0,0],[0,0,.85],1)
        if repaired:
            # Patch fingers at the shoulder; gaps leave compacted soil visible.
            for x,z,w,d in [(-.12,-.64,.17,.11),(-.06,-.43,.12,.07),(-.17,-.18,.20,.09),(-.08,.0,.14,.13),(-.03,.27,.11,.09),(-.19,.54,.22,.13),(-.07,.72,.13,.08)]:
                mesh.quad([x,.002,z],[w,0,0],[0,0,d],7)
                blades(mesh,x,z,.09+w*.16,2,133*z)
        mesh.prism([1.02,0,.27],[1.02,.11,.27],.44,.38,5,16,.75)
        # Two raised lips leave a shallow sheltered notch at the lower block.
        for x,z in [(1.10,.26),(1.01,.37)]:
            mesh.prism([x,.10,z],[x,.143,z],.14,.12,5,16,.72)
        if repaired:
            mesh.quad([.96,.112,.25],[.076,0,.02],[0,0,.044],227)
        flora(mesh,repaired)
    return mesh.arrays()

def render_details(config,out):
    from render import camera,layer,board
    for kind,eye,target in [('log',[1.04,1.08,2.18],[0,.36,0]),
                             ('floor',[.36,.90,1.37],[0,.15,0])]:
        images = []
        for repaired,clay in [(False,False),(True,False),(True,True)]:
            cam = camera(eye,target,config,clay)
            layer(cam,*coupon(kind,repaired))
            images.append(Image.fromarray(cam['col']))
        board(images,['Issue study / schematic','Proposed construction','Plain material / silhouette'],
              out/(kind+'.png'),{'log':'04   Log / longitudinal joint and broken end',
              'floor':'05   Path shoulder / growth stages and forest floor'}[kind])
