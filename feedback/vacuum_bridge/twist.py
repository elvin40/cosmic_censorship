"""Kasner (-1,2,2)/3, twist sector w_ee+(5/e)w_e = Lap w (e=3t^{1/3} scaled), rough data at e=1, evolved to e->0.
Coefficient of the rate-2/3 mode (w=e^-4) from the partner w2=e^-4(e^2-r^2)_+, against late amplitude."""
import numpy as np
def go(N,w0f,v0f,e1=.1,R=1.4):
    dr=R/N; r=(np.arange(N)+.5)*dr; rf=np.arange(N+1)*dr; de=.4*dr
    w=w0f(r); v=v0f(r); e=1.                                   # v=w_e
    c=lambda e,w,v: (e**5*(w*np.where(r<e,-2*e**-3+4*r**2*e**-5,0)-v*np.where(r<e,(e*e-r*r)/e**4,0))*r).sum()*dr
    c1=(1*np.where(r<1,-2+4*r**2,0)*r-(-4)*np.where(r<1,1-r*r,0)*r).sum()*dr
    l0=c(1.,w,v)/c1
    lap=lambda w: np.diff(np.r_[0,rf[1:-1]*np.diff(w)/dr,0])/dr/r
    f=lambda e,w,v:(v,lap(w)-5/e*v)
    out=[]
    while e>e1:
        h=-min(de,.02*e)
        k1=f(e,w,v);k2=f(e+h/2,w+h/2*k1[0],v+h/2*k1[1]);k3=f(e+h/2,w+h/2*k2[0],v+h/2*k2[1]);k4=f(e+h,w+h*k3[0],v+h*k3[1])
        w=w+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); v=v+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); e+=h
        out.append((e,w[0]*e**4))
    o=np.array(out); return l0,o[-1,1],np.interp(.2,o[::-1,0],o[::-1,1]),c(e,w,v)/c1
z=lambda r:0*r
for name,w0,v0 in (('jump of w_e at r=.4',z,lambda r:1.*(r<.4)),('jump of w_e, .8<r<.9',z,lambda r:1.*((r>.8)&(r<.9))),
                   ('jump, .98<r<.99',z,lambda r:1.*((r>.98)&(r<.99))),('kink of w at r=.6',lambda r:np.maximum(.6-r,0),z),('exterior 1.05<r<1.3',z,lambda r:1.*((r>1.05)&(r<1.3)))):
    for N in (1400,2800):
        a=go(N,w0,v0); print(f'{name:24s} N={N} partner coefficient {a[0]:+.6f}  late w*e^4 at e=.1 {a[1]:+.6f}, e=.2 {a[2]:+.6f}  coefficient recomputed at e=.1 {a[3]:+.6f}')
