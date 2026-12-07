import numpy as np

def end_grain():
    # 4 m UV tile; organic changes are restricted to material, 16 pixels/m.
    z,x=np.indices((64,64));xx=x-32;zz=z-32
    w=np.maximum(abs(xx)*.90+abs(zz)*.16,abs(zz)*.91+abs(xx)*.12)
    return np.array([[116,91,67,255],[151,119,78,255],[175,143,101,255],[143,111,75,255]],'u1')[np.where(w<2,1,np.where((w%4)<1,3,2))]
