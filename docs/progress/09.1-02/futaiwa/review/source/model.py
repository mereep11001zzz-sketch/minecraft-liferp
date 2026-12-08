"""Editable metric solids for the canopy and the construction detail studies."""
import math
import numpy as np

class Model:
    def __init__(self):
        self.points, self.materials = [], []

    def face(self, corners, material):
        for ids in ((0,1,2),(0,2,3)):
            self.points.append([corners[i] for i in ids])
            self.materials.append(material)

    def quad(self, center, u, v, material):
        c, u, v = map(np.asarray, (center,u,v))
        self.face([c-u-v,c+u-v,c+u+v,c-u+v],material)

    def prism(self, a, b, width_a, width_b, material, bearing=0., aspect=1.):
        a,b = np.array(a),np.array(b)
        axis = b-a
        axis = axis/np.linalg.norm(axis)
        ref = np.array([0.,0.,1.]) if abs(axis[2])<.9 else np.array([1.,0.,0.])
        u = np.cross(axis,ref)
        u /= np.linalg.norm(u)
        v = np.cross(axis,u)
        t = math.radians(bearing)
        u,v = math.cos(t)*u+math.sin(t)*v, -math.sin(t)*u+math.cos(t)*v
        rings = [[p+w*(i*u+j*v*aspect)*.5 for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
                 for p,w in [(a,width_a),(b,width_b)]]
        self.face(rings[0],material)
        self.face(rings[1],material)
        for i in range(4):
            j = (i+1)%4
            self.face([rings[0][i],rings[0][j],rings[1][j],rings[1][i]],material)

    def crown(self, p, radius, form, index, settings, direction=None):
        # Dimensions in settings are half-spans per metre of design radius.
        w,h,d = settings[form]
        r = radius*(.88+.08*(index%4))
        p = np.array(p)
        angle = math.radians(index*137.5)
        u = np.array([math.cos(angle),0.,math.sin(angle)])
        v = np.array([-u[2],0.,u[0]])
        y = np.array([0.,1.,0.])
        mat = {'pine':220,'oak':221,'alder':222}[form]
        center = p+y*.12*r
        self.prism(center-y*h*r*.53,center+y*h*r*.53+u*r*.12,
                   2*w*r,1.7*w*r,mat,index*137.5,d/w)
        # One irregular skirt along an outer face. Holes and fringes stay on the leaf card.
        self.quad(center+u*w*r*.74, v*d*r*.91, (u*.65-y*.28)*r,mat)
        if form=='alder':
            self.quad(center-v*d*r*.73,u*w*r*.8,(-v*.36-y*.35)*r,mat)

    def arrays(self):
        return np.array(self.points,dtype='f4'),np.array(self.materials,dtype='i2')


def revised_trees(records, config, ground, veterans, mesh=None):
    mesh = Model() if mesh is None else mesh
    for key, tree in records.items():
        anchors = tree.get('anchors',[])
        radius = tree.get('design_radius_m')
        if not anchors or not radius:
            continue
        for index, anchor in enumerate(anchors):
            branch = tree['segments'][anchor['parent']]
            direction = np.array(branch['end'])-branch['start']
            mesh.crown(anchor['p'],radius,anchor['form'],index,config['crown'],direction)
        if not veterans or key not in config['veterans']:
            continue
        spec = config['veterans'][key]
        root = np.array(tree['origin'])
        y = np.array([0.,1.,0.])
        axis = [s for s in tree['segments'] if s['part']=='stem']
        upper = max(axis,key=lambda s:s['end'][1])
        head = np.array(upper['end'])
        theta = math.radians(spec['bearing'])
        out = np.array([math.cos(theta),0.,math.sin(theta)])
        width = tree['stem_width_m']
        bark = {'pine':8,'oak':9,'alder':10}[anchors[0]['form']]
        # Thicken the lower stem over the existing stem axis; its end stays embedded.
        knee = root+y*spec['first']
        mesh.prism(root-y*.12,knee,width*1.38,width*.84,bark)
        for i, weight in enumerate((1.,.78,.58)):
            t = theta+i*2.17
            toe = root + spec['root']*weight*np.array([math.cos(t),0.,math.sin(t)])
            toe[1] = ground(toe[0],toe[2])-.07
            mesh.prism(root+y*.32,toe,width*.61,width*.17,bark,t*180/math.pi,.68)
        leader = head+y*spec['leader']+out*.55
        mesh.prism(head-y*.18,leader,width*.44,width*.12,bark)
        # Low lateral, asymmetric upper scaffold, then crown on the leader.
        for i,(start, end) in enumerate([(knee,knee+y*1.5+out*spec['spread']),
                (head-y*.15,head+y*spec['leader']*.48-out*spec['spread']*.85)]):
            mesh.prism(start,end,width*.50,width*.15,bark)
            mesh.crown(end,radius*.9,anchors[0]['form'],i+10,config['crown'],end-start)
        side = np.array([-out[2],0.,out[0]])
        for i,(fraction,direction) in enumerate(((.32,side-out*.34),(.62,out+side*.22),
                                                  (.78,-side-out*.18))):
            seat = head+(leader-head)*fraction
            end = seat+direction*spec['spread']*(1.15-fraction)+y*spec['leader']*.13
            mesh.prism(seat,end,width*(.41-fraction*.16),width*.12,bark)
            mesh.crown(end,radius*(1.26-fraction*.28),anchors[0]['form'],16+i,config['crown'],end-seat)
        mesh.crown(leader,radius*1.12,anchors[0]['form'],14,config['crown'],leader-head)
    return mesh.arrays()
