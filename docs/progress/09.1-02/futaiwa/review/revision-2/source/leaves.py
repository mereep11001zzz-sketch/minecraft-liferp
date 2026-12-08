"""Closed folded envelope aligned with a real terminal branch. Units are metres."""
import numpy as np
from model import Model

class ForkedCrown(Model):
    def crown(self, p, radius, form, index, settings, direction=None):
        w,h,d = settings[form]
        r = radius*(.88+.08*(index%4))
        u = np.asarray(direction,dtype=float).copy()
        horizontal = np.linalg.norm(u[[0,2]])
        if horizontal < .001:
            t = np.deg2rad(index*137.5)
            u = np.array([np.cos(t),1.,np.sin(t)])
            horizontal = 1.
        pitch = np.clip(u[1]/horizontal,-.35,.52)
        u[1] = 0
        u /= horizontal
        v = np.array([-u[2],0.,u[0]])
        y = np.array([0.,1.,0.])
        if index%2:
            v = -v
        roll = (-1 if index%2 else 1)*(.13+.065*(index%3))
        center = np.asarray(p)+y*.12*r
        def pos(a,b,c):
            return center+r*(u*a*w+v*b*d+y*(c*h+pitch*a*w+roll*b*d))
        # Three contiguous strips share one skin. The middle strip stops short
        # of its neighbours, producing a stepped notch in the plan silhouette.
        # The outboard edges taper to zero thickness, avoiding extra side cards.
        edges = [-1.36,-.32,.32,1.22]
        starts = [-.43,-1.22,-.84]
        ends = [1.02+.09*(index%3),.22+.08*(index%4),1.32-.07*(index%3)]
        roof = [.02,.57,.67,.18]
        underside = [.02,-.48,-.34,.18]
        mat = {'pine':220,'oak':221,'alder':222}[form]
        def face(a,b,c,d):
            for tri in ((a,b,c),(a,c,d)):
                if np.linalg.norm(np.cross(tri[1]-tri[0],tri[2]-tri[0]))>1e-10:
                    self.points.append(list(tri))
                    self.materials.append(mat)
        for i,(start,end) in enumerate(zip(starts,ends)):
            def rim(a,side,top):
                j = i+side
                return pos(a,edges[j],(roof if top else underside)[j])
            for top in (False,True):
                face(rim(start,0,top),rim(end,0,top),rim(end,1,top),rim(start,1,top))
            for a in (start,end):
                face(rim(a,0,True),rim(a,1,True),rim(a,1,False),rim(a,0,False))
            for side in (0,1):
                neighbour=i+(1 if side else -1)
                if not 0<=neighbour<3: continue  # zero-thickness outer rim
                spans=[(start,starts[neighbour]),(ends[neighbour],end)]
                for a,b in spans:
                    if a<b:
                        face(rim(a,side,True),rim(b,side,True),rim(b,side,False),rim(a,side,False))
