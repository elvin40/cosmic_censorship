"""Cone data on C of the echoing solutions: candidate production rates. dt = d(-log r_C); zeta = dphi/dt; q=1-mu obeys q'=(1+zeta^2)q-1.
Clocks: t, b = int(1-a)dt, tau = int a(1-a)dt. u = zeta/sqrt(a) is +-1 on every constant (self-similar) state."""
import sys,json;sys.path[:0]=['../ladder'];import numpy as np
from full import load
def rep(nm,w,a,z,P,anti=True):
    """w = dt weights over one half period; z -> -z after it"""
    i=lambda f:np.sum(f*w);H=i(1+0*a);psi=(1+a)*np.log1p(a)-a
    n=z**2/(i(z**2)/H);J=i(n*np.log(np.maximum(n,1e-300)))/H;b=2*i(1-a);tau=2*i(a*(1-a));N=2*i(z**2*(1-a))
    A=np.tile(a,8);U=np.concatenate([(-1)**k*z/np.sqrt(a) for k in range(8)]);dT=np.tile(w*a*(1-a),8);T=np.r_[0,np.cumsum(dT)]
    out=[]
    for S in (.5,1.,2.):                           # smallest window variance: min over start of min_c int (u-c)^2 dtau / S
        best=9.
        for k in range(len(a)):
            m=np.searchsorted(T,T[k]+S);x,d=U[k:m],dT[k:m];c=np.sum(x*d)/np.sum(d);best=min(best,np.sum((x-c)**2*d)/np.sum(d))
        out.append(best)
    print('%-6s P %.4f <a> %.4f <z^2> %.4f <psi> %.4f J %.4f | b/P-period %.4f tau/period %.4f | rate of <z^2>: per t %.4f per b %.4f | N per t %.4f per b %.4f per tau %.4f | min window var of u, tau-length .5,1,2: %.4f %.4f %.4f'%(nm,P,i(a)/H,i(z*z)/H,i(psi)/H,J,b,tau,i(z*z)/H,2*i(z*z)/b,N/P,N/b,N/tau,*out))
if __name__=='__main__':
    from scipy.integrate import solve_ivp          # solution 1: published Fourier table of gr-qc/0304070 (zeta^2 = 2U^2), as in review_a/cone_table.py
    Up=[0.2962634507+0.0905094329j,-0.00901909339-0.02200156878j,-0.002037853110+0.00159029448j,2.55305777e-4+1.73238389e-4j,1.1239071e-5-3.6797294e-5j];D=3.445452402
    U=lambda t:2*sum((z*np.exp(2j*np.pi*(2*k+1)*t/D)).real for k,z in enumerate(Up));t=(np.arange(1200)+.5)*D/2400
    y=solve_ivp(lambda x,y:-((1+2*U(-x)**2)*y-1),[0,10*D],[.7],rtol=1e-11,atol=1e-12,dense_output=True).sol(9*D-t)[0]
    rep('1',np.full(1200,D/2400),1/y-1,2**.5*U(t-9*D),D)
    for n in ('s2r','s3a','s4a','s4r','s5e'):
        s,h,H=load('../ladder/%s.npz'%n);q=s.cone(h,H);rep(n[1:],H*s.W/s.nt,q['a'],q['F'],2*H)
