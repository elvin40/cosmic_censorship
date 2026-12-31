"""Instantaneous response of delta log g(r) to a unit bump of delta log g at y<r (center gauge): C/2*[f(r)^2+f(y)^2-(int_y^r f/s ds)^2], f=phi_r. Check against the operators; then sign on backgrounds."""
import sys,os; sys.path[:0]=[os.path.abspath('../amplitude_cone')]
from ac import *; from t5 import bode,ZK
def check(o,h,y=.4,wd=.03):
    b,g,gb=o.geo(h); et=np.exp(-((o.x-y)/wd)**2); dg=g*et; dgb=o.A@dg; S=.5*dgb*(o.D@h)+.5*(dg-dgb)*b; num=o.J@(2*o.x*b*(o.B@S)); C=o.ev(g,y)[0]*wd*np.sqrt(np.pi)
    r=np.array([.6,.8,1.]); s,w=np.polynomial.legendre.leggauss(40); f=lambda q:o.ev(b,q); I=np.array([np.sum(w*f(y+(R-y)*(s+1)/2)/(y+(R-y)*(s+1)/2))*(R-y)/2 for R in r]); return o.ev(num,r),C/2*(f(r)**2+f(y)**2-I**2)
def sign(o,h):
    y=np.linspace(.02,1,250); f=o.ev(o.B@h,y); c=np.r_[0,np.cumsum((f[1:]/y[1:]+f[:-1]/y[:-1])/2*np.diff(y))]; K=f[None]**2+f[:,None]**2-(c[None]-c[:,None])**2; m=np.triu(np.ones_like(K),1)>0; return (K[m]<0).mean(),K[m].min()/K[m].max()
if __name__=='__main__':
    for n in range(5): o=Ops(96); h,_=bode(ZK[n],o); a,b=check(o,h); print('n',n,'operator',np.round(a,5),'formula',np.round(b,5),'| fraction of (y,r) with negative kernel %.3f, min/max %.3f'%sign(o,h))
    B,St=bgrun(TAGS[0],128,Tend=7.8)
    for T in 4.0+np.arange(6)*HE/6:
        for M in (64,96): o=Ops(M); h=state(B,St,T,M)[1]; print('T %.2f M %d'%(T,M),'fraction negative %.3f min/max %.3f'%sign(o,h),'check',*[np.round(q,4) for q in check(o,h)] if M==96 else '')
