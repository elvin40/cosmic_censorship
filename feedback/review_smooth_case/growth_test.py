"""Claim 2: perturbations of homogeneous collapse. (A) nonlinear evo.py, central differences +-eps at fixed (u,r), least-squares removal of translation and shift.
(B) own linear operator (zoo.Lop) incl. rough control with predicted growth rate (1-2 alpha)/3."""
import sys; sys.path[:0]=['<repo>/feedback']
import numpy as np
from evo import Ops,step
from scipy.optimize import brentq
from scipy.linalg import expm
from multiprocessing import Pool
Rc0=.5**1.5
def hF(R,et):                                   # exact h at area radius R on the outgoing cone with tip |eta|=et (normalized slice: |eta|=1-s)
    y=np.atleast_1d(R)/et**1.5; s=np.array([0. if v<1e-300 else brentq(lambda s:s*np.sqrt(1-s)-v,0,.64,xtol=1e-16) for v in y])
    return -(3**.5/2)*(np.log(et)+np.log(1-s))+(3**.5/2)*s/(1-1.5*s),s
def hu(R,et):                                   # d_u h at fixed R; u*-u=(2/3)et^1.5
    d=1e-5*et; return (hF(R,et-d)[0]-hF(R,et+d)[0])/(2/3*((et+d)**1.5-(et-d)**1.5))
V={'bump':lambda y:np.exp(-((y-.4)/.15)**2),'cos 9x':lambda y:np.cos(9*y),'x^3':lambda y:y**3,'bump near cone':lambda y:np.exp(-((y-.85)/.08)**2)}
def nl(a):
    nm,N,eps=a; o=Ops(N); Ts=[0,1,2,3,4,5]; R0=1.01*Rc0; out={}
    for sg in (1,-1):
        h=hF(R0*o.x,1.)[0]+sg*eps*V[nm](R0*o.x/Rc0); R=R0;u=0.;S=[]
        for T in Ts:
            ut=2/3*(1-np.exp(-T))
            while u<ut-1e-15:
                rc=Rc0*(1-1.5*u)
                if R>1.04*rc: h=o.ev(h,o.x*1.01*rc/R); R=1.01*rc
                g,gb=o.geo(h)[1:]; dt=min(12./N**2,1.2/N/gb[-1]); _,_,du=step(o,h,R,dt)
                if u+du>ut:                      # hit ut by secant on dt
                    for _ in range(4): dt*=(ut-u)/du; _,_,du=step(o,h,R,dt)
                h,R,du=step(o,h,R,dt);u+=du
            rc=Rc0*np.exp(-T); S.append(o.ev(h,np.linspace(0,1,81)*rc/R))
        out[sg]=np.array(S)
    r=[]
    for T,dh in zip(Ts,(out[1]-out[-1])/(2*eps)):
        rr=np.linspace(0,1,81)*Rc0*np.exp(-T); et=np.exp(-2*T/3); t=hu(rr,et); A=np.array([t/abs(t).max(),np.ones(81)]).T
        c=np.linalg.lstsq(A,dh,rcond=None)[0]; r.append((abs(dh).max(),c[0],c[1],abs(dh-A@c).max()))
    return nm,N,eps,np.array(r),Ts
if __name__=='__main__':
    print('(A) nonlinear; columns: sup|dh|, translation part, shift part, residual, residual*exp(4T/3)/(1+T)')
    with Pool(9) as P:
        for nm,N,eps,r,Ts in P.imap(nl,[(n,N,e) for n in V for N,e in ((64,1e-6),(96,1e-6),(64,1e-5))]):
            print(nm,'N',N,'eps',eps); [print('   T %d  %.4e %+.4e %+.4e %.3e  %.3f'%(T,*q,q[3]*np.exp(4*T/3)/(1+T))) for T,q in zip(Ts,r)]
    from zoo import Lop
    print('(B) linear operator; residual after removal of translation and shift (least squares); local rate')
    for N in (96,160):
        o=Ops(N); h=hF(Rc0*o.x,1.)[0]; k,M,al=Lop(o,h); L=M/al; t=k/al+o.x*(o.D@h); A=np.array([t,np.ones(N)]).T
        E1=expm(L); 
        for nm,v,pr in [(n,V[n](o.x),-4/3) for n in V]+[('rough (1-x)^%.2f'%a,(1-o.x)**a,(1-2*a)/3) for a in (0.,.1,.25,.4,.75)][1:]:
            q=[]; 
            for T in range(9): q.append(abs(v-A@np.linalg.lstsq(A,v,rcond=None)[0]).max()); v=E1@v
            q=np.array(q); print('  N %d %-16s predicted rate %+.3f  residual'%(N,nm,pr),np.array2string(q,precision=2),'rates',np.round(np.diff(np.log(q)),3))
