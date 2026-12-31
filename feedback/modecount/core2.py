"""Regular perturbation of the self-similar core with drift k: effective radius X_eff at which the far wave X^(2p0cos a-1) sin(2 p0 sin a log(X/X_eff)) has its node"""
import sys; sys.path.insert(0,'../ladder'); import numpy as np
from core import css
def ph(k,lam,L=7.5,mass=True):
    s,h=css(k,np.exp(L),12,18,.6); x=s.x; I=np.eye(s.nx); dt=I-s.A; th=dt@h; G=np.exp(s.I@(th*th*s.xi)); B=s.A@G; up=B-x>=0
    hx=(k-(G-B)*th*s.xi)/(B-x); dG=G[:,None]*(s.I@((2*th*s.xi)[:,None]*dt)); dB=s.A@dG
    M=(B-x)[:,None]*s.D+hx[:,None]*dB+(th*s.xi)[:,None]*(dG-dB)+((G-B)*s.xi)[:,None]*dt-lam*I
    v=np.r_[1,np.linalg.solve(M[1:,1:],-M[1:,0])]
    v=-((dB-(B/G)[:,None]*dG)@v)/G if mass else s.A@v; l=np.log(x[1:]); w=l>3; y=v[1:][w]; l=l[w]; c=(lam-1)/np.sqrt(3*(k*k-1)); p0=np.sqrt(.75*(k+1)/(k-1)); e=2*p0*c-1; q=2*p0*np.sqrt(1-c*c)
    ww=np.exp(-e*l); F=np.c_[np.ones_like(l),np.exp(e*l)*np.cos(q*l),np.exp(e*l)*np.sin(q*l)]; a=np.linalg.lstsq(F*ww[:,None],y*ww,rcond=None); r=np.abs(F@a[0]-y)*ww
    A,Bs=a[0][1:]; f=np.arctan2(A,Bs)  # A cos+B sin = R sin(q l+f)
    return -f/q, np.pi/q, r.max()/np.hypot(A,Bs)   # log X_eff modulo pi/q
if __name__=='__main__':
    for k in (1.5,2.,2.5,3.,4.):
        for lam in (.3,1.,2.,.9*(1+np.sqrt(3*(k*k-1)))):
            if lam<1+np.sqrt(3*(k*k-1)): print(k,round(lam,2),'log X_eff %.3f mod %.3f err %.1e'%ph(k,lam))
