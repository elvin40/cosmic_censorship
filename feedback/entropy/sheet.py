"""Light-sheet quantities on ingoing rays (V = start radius, tip at the regular center). l = affine distance from the tip, dr/dl = 1 there.
|dl/dr| = k(r)/k(center) on the ray (k = r_v/(1-mu)), A(r)=log of it. Checks:
 (1) K = log(L/V), L = total affine length; (2) T = D(dl/L || dr/V) = mean of A in dl/L minus K, against V^-1 int lam psi(a) dr
 (3) S = pi int l r^2 phi_l^2 dl <= mu0*pi V^2; closed form S/(pi V^2) = 1/2-(1-mu0)+V^-2 int l r_l^2 dl
 (4) Sm = 2 pi int l(1-l/L) r^2 phi_l^2 dl <= 2 pi V^2 (1-e^-K)"""
import sys;sys.path[:0]=['../refcode','../raymean','../review_scan','../order2','../order_proof']
import numpy as np,ref,red
from core import thr
tz=lambda y,x:np.sum(np.diff(x)*(y[1:]+y[:-1])/2)
ct=lambda y,x:np.r_[0,np.cumsum(np.diff(x)*(y[1:]+y[:-1])/2)]
if __name__=='__main__':
    print('data x N q | K  log(L/V) | T(psi) T(relent) | mu0  S/(pi V^2) closed | Sm/(2piV^2) 1-e^-K')
    for nm in ('one','packet','core','lin'):
        f0=red.FAM[nm];v=np.linspace(0,3,401);s=thr(v,f0(v))
        for x in (.3,.9,.99):
            for N in (401,1601):
                v,vp=ref.lin(3.,N);A,E,C,T,last,n=ref.go(v,vp,x*s*f0(v),store=2);K=ref.Klog(E,vp[::2])[0]
                q=(N-1)//4;j=2*q;c=np.arange(q+1)
                r=A[c,1,0,j][::-1].copy();m=A[c,3,0,j][::-1].copy();k=(A[c,4,0,j]/vp[j])[::-1].copy();lam=((A[c,0,0,j]+vp[j])/vp[j])[::-1].copy()
                r[0]=0;m[0]=0;k[0]=lam[0];V=r[-1];e=k/k[0];a=np.log(e);l=ct(e,r);L=l[-1]
                mu=np.r_[0,2*m[1:]/r[1:]];b=mu/(1-mu);T1=tz(lam*((1+b)*np.log1p(b)-b),r)/V;T2=tz(e*a,r)/L-np.log(L/V)
                g=lambda w:np.sum(np.diff(a)*(w[1:]+w[:-1])/2)       # int w dA, dA = zeta^2 dr/r
                S=g(r*l/e)/V**2;S2=.5-(1-mu[-1])+tz(l/e,r)/V**2;Sm=g(r*l*(1-l/L)/e)/V**2
                assert S<=mu[-1]+1e-3 and Sm<=1-np.exp(-K[q])+1e-3
                print(nm,x,N,q,'| %.5f %.5f | %.5f %.5f | %.4f %.4f %.4f | %.5f %.5f'%(K[q],np.log(L/V),T1,T2,mu[-1],S,S2,Sm,1-np.exp(-K[q])),flush=True)
