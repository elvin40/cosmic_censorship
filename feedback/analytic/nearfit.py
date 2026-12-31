"""fit log R = p log(V-y) + a + b cos(w x) + c sin(w x), x=log(V-y), w=2 pi/((1-a)H) free near 5.94, for V-y between lo and .4"""
import numpy as np,sys,glob
for f in sorted(glob.glob('out/near_*.npz')):
    P=np.load(f)['P']
    for lo in (.05,.02,.01):
        g=(P[:,0]<.4)&(P[:,0]>lo);x,y=np.log(P[g]).T;b=None
        for w in np.linspace(5,7,81):
            A=np.array([x,1+0*x,np.cos(w*x),np.sin(w*x)]).T;q,r=np.linalg.lstsq(A,y,rcond=None)[:2];r=np.sum((A@q-y)**2)
            if b is None or r<b[0]: b=(r,w,q)
        print(f,'V-y>%.2f points %d: exponent %.3f, frequency %.2f, amplitude %.2f, rms %.3f'%(lo,g.sum(),b[2][0],b[1],np.hypot(*b[2][2:]),(b[0]/g.sum())**.5))
