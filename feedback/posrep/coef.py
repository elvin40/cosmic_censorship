"""Singular coefficient: K(V) for data sc(1-e)*f0 + ramp(x,d0,D); derivative in the core amplitude only (e d/de is singular part ~ e^(2 gamma)).
Prints, for rays V, min and max over e in [1e-9,1e-5] of P = [-dK/de]*e^(1-2gamma)*(V-VC)^2."""
from slow import *
def one(N,x,d0,D,ms,zs=(.1,.3,1.,2.5),R=None):
    v,vp=grid(N,VC+(R or 3)*D);q=v[::2];sc=core(v,vp);J=[int(np.argmin(abs(q-VC-z*D))) for z in zs];g=ramp(v,x,d0,D);o=[]
    for m in ms:
        e=10**(-m);A,E,C,T,l,n=go(v,vp,np.vstack([sc*(1-e)*f0(v)+g,sc*f0(v)]))
        if l<len(v)-1: return None
        K=Klog(E,vp[::2]);o.append(K[1][J]*e**.252*(q[J]-VC)**2)
    return q[J]-VC,g[::2][J],K[0][J],np.array(o),np.nanmax(C[:,8])
if __name__=='__main__':
    N=int(sys.argv[1]);np.set_printoptions(precision=3,suppress=True,linewidth=200)
    for D in (3.,30.,300.,3000.):
        for x in map(float,sys.argv[2].split(',')):
            r=one(N,x,.3,D,np.arange(4.5,9.1,.5))
            if r is None: print('D',D,'x',x,'singular',flush=True);continue
            print('D %g x %g'%(D,x),'c',r[1],'K',r[2],'min',r[3].min(0),'max',r[3].max(0),'cerr %.0e'%r[4],flush=True)
