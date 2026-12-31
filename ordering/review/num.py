"""K2 checks at two resolutions. Uses ../evo.py, ../convex.py (read only). ops cached files already exist for N=64,96."""
import sys,json;sys.path.insert(0,'..');sys.dont_write_bytecode=True
import numpy as np
from evo import Ops
from convex import rk
def run(o,f,R,mumax=.95,rmin=4e-3):
    """follow [0,R]; return outcome,u,rho/R, first (kappa_edge) data, worst monotonicity: h',h'',(edge) omega*lambda^2, and max mu in the interior minus edge"""
    h=f(o.x*R);R0=R;u=0;L=0.;bad=[0,0,0];pw=None;first=None
    while R>rmin*R0:
        b,g,gb=o.geo(h);mu=1-gb/g;h1=o.D@h/R;h2=o.D@(o.D@h)/R**2
        bad[0]=min(bad[0],h1.min()/abs(h1).max());bad[1]=min(bad[1],h2.min()/max(abs(h2).max(),1e-99));bad[2]=max(bad[2],mu.max()-mu[-1])
        W=np.log(max(h1[-1],1e-99))+2*L
        if pw is not None: bad_w[0]=min(bad_w[0],W-pw)
        else: bad_w=[0.]
        pw=W
        if mu[-1]>mumax: return 1,u,R/R0,bad+bad_w
        if not np.isfinite(mu[-1]): return 9,u,R/R0,bad+bad_w
        d=min(8./o.N**2,1./o.N)*R/gb[-1]
        q=lambda G,B,r:(G[-1]-B[-1])/(2*r); q0=q(g,gb,R)
        h,R=rk(o,h,R,d);_,g,gb=o.geo(h);L-=d*(q0+q(g,gb,R))/2;u+=d
    return -1,u,R/R0,bad+bad_w
def vc(o,f,hi,n=18):
    a,b=0,hi
    for _ in range(n):
        c=(a+b)/2
        if run(o,f,c)[0]==-1:a=c
        else:b=c
    return (a+b)/2
D={'r':lambda r:2.5*r,'r^2':lambda r:3*r**2,'r+20r^8':lambda r:r+20*r**8,'.05r+3r^12':lambda r:.05*r+3*r**12,
 'K2 not K3 bump':lambda r:.3*r+.5*np.log(np.cosh(8*(r-.5))/np.cosh(4.))*1.0+4*r}      # h''=32 sech^2(8(r-.5))
if __name__=='__main__':
    out={}
    for k,f in D.items():
        for N in(64,96):
            o=Ops(N) if N not in out else None
            v=vc(o,f,1.6);print(k,'N',N,'v_c %.5f'%v)
            for e in(-.03,.01,.03,.1):
                s=run(o,f,v*(1+e));print('   e=%5.2f out=%2d u=%.4f rho/v=%.4f  min h1 %.0e min h2 %.0e max(mu-mu_edge) %.0e min dln(w lam^2) %.0e'%((e,)+s[:3]+tuple(s[3])),flush=True)
