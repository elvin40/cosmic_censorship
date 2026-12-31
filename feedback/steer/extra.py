"""Refocusing checks for STEER.md 1.2. Units E=1. (a) narrow beam lensed at distance b ; (b) shell focused by beam 1, then by beam 3."""
import numpy as np
# (a) uniform beam, radius w: after a kick 8 sig/b, focal line at b^2/(8 sig); invariant mass of the beam from the spread of directions
for sig,b in((1.2,16.1),(1.5,40.3),(1.2,160.)):
    x=np.random.default_rng(0).uniform(-1,1,(200000,2));x=x[(x**2).sum(1)<1]; w=.3
    X=np.array([b,0])+w*x; k=-8*sig*X/(X**2).sum(1)[:,None]; m=sig*np.sqrt(((k-k.mean(0))**2).sum(1).mean())
    print('beam lensed at b=%g, s^2=%g: invariant mass %.2e, focal line half-length %.2f, R/(2m)=%.1f (small-angle, independent of w)'%(b,sig,m,2*w,2*w/(2*m)))
# (b) shell
def run(sig,d,w,E3):
    x=np.linspace(-.5,.5,4001);wt=np.cos(np.pi*x)**2;wt/=wt.sum();L=d/np.tan(2*np.arctan(4/d));r0=d+w*x
    s1=-np.tan(2*np.arctan(4*sig/r0));r1=r0+L*s1
    def worst(r,s,zs):                                   # min over z and energy fraction f of R_f/(2 m_f)
        out=np.inf
        for z in zs:
            q=np.abs(r+s*z);i=np.argsort(q);c=np.cumsum(wt[i]);m=sig*c*np.sin(np.arctan(np.abs(s).mean()));g=c>.02
            out=min(out,(q[i][g]/(2*m[g])).min())
        return out
    f1=d/abs(s1.mean());a=worst(r0,s1,np.linspace(.9,1.1,401)*f1)
    s2=np.tan(np.arctan(s1)-2*np.arctan(4*sig*E3/r1));zf=(-r1/s2).mean()
    c=worst(r1,s2,np.linspace(.5,1.5,1001)*zf) if zf>0 else np.inf
    return abs(r1).min(),a,c
print('shell: ring radius at beam 3; min R/(2m) at first focus; same at the focus caused by beam 3 (rings with zero length assumed: worst case)')
for d,w,E3 in((1000,2,1),(1000,2,100),(100,1,1),(40,1,1),(20,1,1)):
    for sig in(.7,.8,1.2,1.5,2):print('  d=%g w=%g E3=%g s^2=%g: ring %.1f, 16m2m3/R^2=%.3f, first focus %.1f, second focus %.1f'%(d,w,E3,sig,*(lambda q:(q[0],16*sig**2*E3/q[0]**2,q[1],q[2]))(run(sig,d,w,E3))))
# (c) focal point behind a beam on the first cone: integrate q' = -q^2 - 4 pi T_vv, q = 1/v before the beam (disc of radius w, energy E, retarded coordinate U)
def focus(E,U,w,psi,tau=1e-3):
    r=U/(1-np.cos(psi));q=1/r-4*E*(1-np.cos(psi))/w**2;return np.inf if q>=0 else r-1/q
for w in(.9,.99,1.01,1.1):print('  cone: w^2/(4EU)=%.3f, psi=1: focal point at v=%s (beam at v=%.2f)'%(w*w,focus(1.,1.,2*w,1.),1/(1-np.cos(1.))))
