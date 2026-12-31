"""Self-similar interiors from the ODE (K to 50 digits), no Newton: background h on Chebyshev nodes, residual, energy E of the amplitude perturbation, check of the identity dE/dT=2E-flux, and the quadratic cone test."""
from ac import *
import json
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
ZK={int(n):float(v) for n,v in json.load(open(HH+'/../counting/smooth_zeros.json')).items()}
def bode(K,o,L=60.,flip=1):
    """l=-log t; returns h, p, Z(=G^2), xi at nodes and at quadrature points YQ (r_c=1)"""
    q=1-K;k=np.sqrt(K);kap=K/q;a=1/K;e=1e-3
    # centre series (two terms, css_count) at 1e-3 is not enough for 1e-10: start at 1e-4 with log p
    def f(l,y): p=np.exp(y[1]);w=y[0]; return [kap*(1-w)+p*w*(a*w*w+2*w-1),-1-p*(1+2*w+a*w*w),p,p*w/k]
    x=1e-7; s=solve_ivp(f,[-np.log(1-x),L],[kap*x/2+K*(4-3*K)/(12*q*q)*x*x,np.log(1/x-(2-K)/(2*q)),np.log(x),0],rtol=3e-14,atol=1e-15,method='DOP853',dense_output=True)
    Lc=s.y[2,-1]; tab=s.sol
    def at(X):
        l=np.array([np.nan if (z<=1.0001*x*np.exp(-Lc) or z>=1-1e-15) else brentq(lambda l:tab(l)[2]-Lc-np.log(z),-np.log(1-x),L,xtol=1e-14,rtol=1e-14) for z in X]); return l
    l=at(o.x); y=np.array([tab(z) if z==z else [np.nan]*4 for z in l]); w,p,ph=y[:,0],np.exp(y[:,1]),y[:,3]; h=ph+w/k; h[0]=-k*x/(2*q); h[-1]=s.y[3,-1]+s.y[0,-1]/k
    lq=at(YQ); y=tab(lq); wq,pq,Rq=y[0],np.exp(y[1]),np.exp(y[2]-Lc); G=Rq*(wq*(1+2*q*pq)-K)/(wq+K)
    return h,dict(p=pq,w=wq,G=G,xi=lq/(2*q),phi=y[3],Ginf=q/(1+K))
if __name__=='__main__':
    from t3 import efun,Dn
    for n in range(8):
        K=ZK[n]
        for M in (48,72,96):
            o=Ops(M); h,b=bode(K,o); T,Mm,S,f=ops(o,h); F=T@h; res=abs(F-F.mean()).max(); d=efun(o,h,K); 
            Z=d['Z']; Zc=((lambda v:v)(o.A@hu_(o,h))); zx=np.gradient
            pe=abs(d['p']/b['p']-1); r2=np.sqrt(Z)/b['G']; 
            Zx,e1=Dn(o,Z); Xx,e2=Dn(o,d['X']); c1=WQ/d['xix']*Z; c2=WQ*Zx; a=c2.sum(); be=(c2*d['X']).sum(); e=(c1*Xx**2+c2*d['X']**2).sum()
            print('n %d M %d K %.8f k-res %.1e (F/k %.6f) sqrtZ/G spread %.1e fit %.0e %.0e | grad part %.5f const part %.5f min E*2 = %.5f, relative to grad part %.3f'%(n,M,K,res,F.mean()/np.sqrt(K),r2.max()/r2.min()-1,e1,e2,(c1*Xx**2).sum(),a,e-be*be/a,(e-be*be/a)/(c1*Xx**2).sum()),flush=True)
