"""Smooth self-similar R^3xS^n vacuum solutions: spectral Newton + S^2xS^n symmetric rates. Exact linearization by complex step.
Reduced Bondi system: (ln g)_x=x psi_x^2, (x gt)_x=(1-2x^2 V)g, V=-exp(2psi/k),
2(d_tau+x d_x)(x psi)_x+2k = x^-1 (x^2 gt psi_x)_x - x g V'(psi).   Cone: gt=2x. Rate 1 = time shift."""
import os; os.environ['OMP_NUM_THREADS']='4'
import numpy as np, sys
from numpy.polynomial import chebyshev as C
import scipy.linalg as la
from az_shoot import interior
def grid(N,X,L):
    c=np.sort(-np.cos(2*np.pi*np.arange(N)/(2*N-1)))*-1; c=np.sort(c)      # includes +1, not -1
    K=np.log(1+X/L); x=L*np.expm1(K*(c+1)/2); J=L*K*np.exp(K*(c+1)/2)/2
    V=C.chebvander(c,N-1); Vi=np.linalg.inv(V)
    dV=np.array([C.chebval(c,C.chebder(e)) if j else 0*c for j,e in enumerate(np.eye(N))]).T
    iV=np.array([C.chebval(c,C.chebint(e,lbnd=-1)) for e in np.eye(N)]).T
    return x,(dV@Vi)/J[:,None],(iV@Vi)*J[None,:]
def metric(p,k,o):
    x,D,I=o; q=D@p; g=np.exp(I@(x*q*q)); V=-np.exp(2*p/k); return g,(I@((1-2*x*x*V)*g))/x,V,q
def F(p,k,o):       # right side of 2(x psi)_x,tau = F
    x,D,I=o; g,gt,V,q=metric(p,k,o); H=p+x*q; W=x*gt*q
    return -2*x*(D@H)-2*k+W+D@(x*W)*1. -0*W if False else -2*x*(D@H)-2*k+2*gt*q+x*(D@(gt*q))-x*g*V*2/k
def jac(p,k,o):
    n=len(p); J=np.zeros((n,n))
    for j in range(n): z=p.astype(complex); z[j]+=1e-30j; J[:,j]=F(z,k,o).imag/1e-30
    return J
def solve(cT,N,Xf=1.02,n=2.,v0=None):
    k=np.sqrt(n/(n+2)); s=interior(cT,n,T=55); xc=np.exp(s.y[3,-1]); X=Xf*xc; o=grid(N,X,min(1.,.5/np.sqrt(1+abs(cT)))*1.)
    xs=np.exp(s.y[3]); m=xs<.97*xc
    # psi from gamma=x psi_x, center value exp(2psi0/k)=(k^2-3cT)/2 (V0=-1)
    from scipy.interpolate import CubicSpline
    from scipy.integrate import cumulative_simpson
    ss=np.linspace(s.y[3,0],np.log(.97*xc),20001); i=np.unique(s.y[3],return_index=True)[1]
    gs=CubicSpline(s.y[3][i],s.y[2][i])(ss); ps=k/2*np.log((k*k-3*cT)/2)+k*np.exp(ss[0])+np.r_[0,cumulative_simpson(gs,x=ss)]
    P=CubicSpline(np.exp(ss),ps); a=np.linspace(.6*xc,.97*xc,60); f=C.Chebyshev.fit(a,P(a),9)
    p=np.where(o[0]<.8*xc,P(np.clip(o[0],np.exp(ss[0]),None)),f(o[0]))
    for i in range(40):
        J=jac(p,k,o); d=np.linalg.solve(J,-F(p,k,o)); p=p+d*min(1,.5/abs(d).max())
        if abs(d).max()<1e-10: break
    return p,k,o,abs(d).max(),abs(F(p,k,o)).max()
def rates(p,k,o):
    x,D,I=o; B=2*(np.eye(len(x))+x[:,None]*D); w,v=la.eig(np.linalg.solve(B,jac(p,k,o))); j=np.argsort(-w.real); return w[j],v[:,j]
if __name__=='__main__':
    for cT in map(float,sys.argv[1].split(',')):
        for N in map(int,sys.argv[2].split(',')):
            for Xf in (1.01,1.1):
                p,k,o,d,r=solve(cT,N,Xf); w,_=rates(p,k,o); g,gt,V,q=metric(p,k,o); x=o[0]
                h=gt-2*x; from scipy.interpolate import BarycentricInterpolator as BI
                i=np.argmax(h<0); xc=np.interp(0,[-h[i-1],-h[i]],[x[i-1],x[i]])
                c0=(k*k-2*np.exp(2*p[0]/k))/3
                print(f'cT0 {cT:.6g} N {N} X/xc {Xf} step {d:.0e} res {r:.0e} center: cT~{c0:.6g} xc~{xc:.5f} y*~{np.interp(xc,x,gt/g):.5f} rates',np.round(w[:7],5),flush=True)
