"""Claim 1 on nonlinear differences of two evolutions (evo.py), background neither self-similar nor critical. X=dphi-dm/(r^2 A) at equal (u,r)."""
import sys; sys.path.insert(0,'..'); sys.dont_write_bytecode=True
import numpy as np
from evo import *
from numpy.polynomial import chebyshev as Ch
N=96;o=Ops(N);R0=2.2
def prof(p,eps): r=R0*o.x; return gauss(r,p,w=.5)+.3*p*gauss(r,1.,r0=.4,w=.6)+eps*(np.cos(3*r)+r*r*np.exp(-r))
def run(h,us,dt=2e-4):                       # fixed-step evolution, record fields on grid r at times us (cubic in u not needed: us on grid by last short step)
    R=R0;u=0.;out=[]
    for U in us:
        while u<U-1e-13:
            d=min(dt,1.2/N,12./N**2); h2,R2,du=step(o,h,R,d)
            if u+du>U: 
                for _ in range(6): d*=(U-u)/du; h2,R2,du=step(o,h,R,d)
            h,R,u=h2,R2,u+du
        out.append((h.copy(),R))
    return out
def fld(s,r):
    h,R=s;b,g,gb=o.geo(h);ht=(.5*gb*(o.D@h)+.5*o.x*(o.B@g)*b)/R; E=lambda f:o.ev(f,r/R); return [E(q) for q in (o.A@h,o.x*R/2*(1-gb/g),b/R,o.A@ht,g,gb)]
du=.004;p=float(sys.argv[1]) if len(sys.argv)>1 else .25
for U0 in (.5,.9):
    us=U0+du*np.arange(-3,4)
    for eps in (1e-3,1e-4):
        S=[run(prof(p,e),us) for e in (0,eps,-eps)]; Rm=min(s[1] for q in S for s in q); r0=.5*(1-np.cos(np.pi*np.arange(40)/39))
        full=np.linspace(.02,.99,2000)*Rm; f=fld(S[0][3],full); phu=f[3]; A=(f[5]*f[2]-f[3])/f[4]
        z=lambda v:np.round(full[:-1][v[1:]*v[:-1]<0]/Rm,3)
        if eps==1e-3: print('U0',U0,'R',round(Rm,3),'max mu',round((2*f[1]/full).max(),3),'zeros phi_u at r/R',z(phu),'zeros A',z(A))
        for lo,hi in ((.02,.2),(.3,.5),(.55,.75),(.8,.98)):
            r=Rm*(lo+(hi-lo)*r0); F=[[fld(S[k][i],r) for k in range(3)] for i in range(7)]; X=[];ZZ=[]; gb=F[3][0][5]
            for i in range(7):
                a,c,d=F[i]; AA=(a[5]*a[2]-a[3])/a[4]; X.append(((c[0]-d[0])-(c[1]-d[1])/(r*r*AA))/(2*eps)); ZZ.append((a[5]*a[2]/a[3]-1)**2)
            y=2*r0-1; J=2/(Rm*(hi-lo)); dr=lambda v:Ch.chebval(y,Ch.chebder(Ch.chebfit(y,v,26)))*J
            c7=np.array([-1,9,-45,0,45,-9,1])/60/du; dU=lambda V:np.tensordot(c7,np.array(V),1)
            res=[]
            for pw in (2,1,3):
                Zp=[r**pw*q for q in ZZ]; L=dU([Zp[i]*dr(X[i]) for i in range(7)]); Rr=dr(Zp[3]*(gb*dr(X[3])-dU(X))); s=slice(4,-4); res.append(abs((L-Rr)[s]).max()/abs(L[s]).max())
            m=(full>r[0])&(full<r[-1]); print('  eps %.0e r/R %.2f-%.2f: residual %.1e | controls r^1 %.1e r^3 %.1e | singular curve inside: %s'%(eps,lo,hi,*res,bool((np.diff(np.sign(phu[m]))!=0).any() or (np.diff(np.sign(A[m]))!=0).any())),flush=True)
