"""Independent code (../redshift/red.py, central time, adaptive step): second differences of K along segments between critical data, and s*(midpoint)>=1."""
import sys;sys.path.insert(0,'../redshift')
import red,ev_lines as EL,numpy as np
from convex import rnd
from multiprocessing import get_context
def th(r,h):
    f=lambda a:red.q(r,h*a)[0]==0;hi=.01/np.abs(h).max()
    while f(hi):hi*=1.15
    lo=hi/1.15
    while hi-lo>1e-7*hi:
        m=(lo+hi)/2
        if f(m):lo=m
        else:hi=m
    return lo
def job(sd):
    g=np.random.default_rng(sd);r=red.grid(4.,1000);h=[rnd(g,r) for _ in '12'];h=[x*th(r,x) for x in h];s=th(r,(h[0]+h[1])/2);X=[red.q(r,.97*((1-t)*h[0]+t*h[1]))[6] for t in np.linspace(0,1,6)];X=np.array(X)[:,60:-5];z=(X[2:]-2*X[1:-1]+X[:-2])/(X[2:]+X[:-2]+1e-3);return sd,s,np.nanmin(z)
if __name__=='__main__':
    with get_context('fork').Pool(4) as P: A=np.array(P.map(job,range(1000,1060)))
    print('60 pairs, 1000 rays: smallest s*(midpoint) %.6f, smallest relative second difference of K %.3g, violations %d %d'%(A[:,1].min(),np.nanmin(A[:,2]),(A[:,1]<1-1e-5).sum(),(A[:,2]<-1e-6).sum()));print(A[np.argsort(A[:,2])[:5]])
