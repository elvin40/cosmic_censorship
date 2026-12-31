"""2c1c3/c2^2 in D=4 directly (order-by-order double precision code): phi_v = (eps+v)^(delta-1) cut smoothly at v=1, plus weak outer shell at V. h=phi+v phi_v"""
import sys,os;sys.path.insert(0,os.path.abspath('../monotone'));from reftest import *
from numpy.polynomial.legendre import leggauss
import json
def grid2(R,N,eps):
    L=np.arcsinh(R/eps);x=np.linspace(0,1,N);v=eps*np.sinh(L*x);v[-1]=R;return v,np.hypot(v,eps)*L/(N-1)
def data3(z,N):
    d,leps,lV,b=z;eps=np.exp(leps);V=np.exp(lV);R=2*V;v,vp=grid2(R,N,eps)
    p=lambda v:(eps+v)**(d-1)*np.exp(-v**4)+b/V*np.exp(-((v/V-1)/.25)**2)
    X,W=leggauss(8);X=(X+1)/2;W=W/2;dv=np.diff(v);phi=np.concatenate([[0],np.cumsum((p(v[:-1,None]+dv[:,None]*X)*W).sum(1)*dv)]);return v,vp,phi+v*p(v)
def r3(z,N):
    v,vp,h=data3(z,N);c1,c2,c3,c4=series(v,vp,h/np.max(abs(h)));n=c1.shape[0]
    with np.errstate(all='ignore'):q=2*c1*c3/c2**2
    i=np.arange(0,N,2)[:,None][:n];ok=(np.arange(N)[None]>=i+N//10)&(i>=N//40)&np.isfinite(q);q=np.where(ok,q,9);k=np.unravel_index(q.argmin(),q.shape);return q[k],v[2*k[0]],v[k[1]],[float(c[k]) for c in (c1,c2,c3,c4)]
if __name__=='__main__':
    for z in ((.3,-8,8,.3),(.3,-8,10,.1),(.3,-12,10,.1),(.2,-8,10,.1),(.2,-12,12,.1),(.35,-12,12,.1)):
        for N in (401,801,1601): print(z,N,r3(z,N),flush=True)
