"""Projected leaf-face area divided by frame area; geometry only, before depth/alpha."""
import numpy as np
from numba import njit

@njit
def frame_layers(triangles, eye, basis, focal, w, h):
    planes = np.array([[0.,0.,1.,-.1], [focal,0.,w/2,0.],[-focal,0.,w/2,0.],
                       [0.,focal,h/2,0.],[0.,-focal,h/2,0.]])
    area=0.
    for xyz in triangles:
        poly=np.empty((10,3))
        poly[:3]=(xyz.astype(np.float64)-eye)@basis
        n=3
        for plane in planes:
            clipped=np.empty((10,3))
            count=0
            for i in range(n):
                a,b=poly[(i-1)%n],poly[i]
                da,db=np.dot(plane[:3],a)+plane[3],np.dot(plane[:3],b)+plane[3]
                if (da<0)!=(db<0):
                    clipped[count]=a+(b-a)*(da/(da-db))
                    count+=1
                if db>=0:
                    clipped[count]=b
                    count+=1
            poly=clipped
            n=count
            if n<3:
                break
        if n>=3:
            twice=0.
            for i in range(n):
                a,b=poly[(i-1)%n],poly[i]
                twice+=(a[0]*b[1]-a[1]*b[0])/(a[2]*b[2])
            area+=abs(twice)*.5*focal*focal
    return area/(w*h)
