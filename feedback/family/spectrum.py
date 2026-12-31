"""Perturbations of F(eps,c) that keep d_sigma, with nonzero Weyl component along the parallel null vector of the seed plane wave.
g(X)=f(v=1,X), f of x-degree n, spin/boost weight w=2-2i eps:
 -4[(w+1)+(n-2-E)/2+eps R](n-E)/2 g - h(n-2-E)(n-E) g + Lap g=0, E=X.d, R=JX.d, h=c(eps(x^2-y^2)-2xy). Rate: nu=(n+4)/3, growth=-nu.
Discretisation: polynomials of degree<=J (tau method in the basis z^a zb^b), quadratic eigenproblem in n."""
import numpy as np, scipy.linalg as sl, sys
def run(ep,cc,J,w):
    idx=[(a,b) for d in range(J+1) for a in range(d+1) for b in [d-a]]; pos={p:i for i,p in enumerate(idx)}; N=len(idx)
    E=np.diag([a+b for a,b in idx]).astype(complex); R=np.diag([1j*(a-b) for a,b in idx])     # R z=i z
    Lap=np.zeros((N,N),complex); h=np.zeros((N,N),complex)
    # x^2-y^2=(z^2+zb^2)/2, 2xy=(z^2-zb^2)/(2i)
    hp=cc*(ep/2-1/(2j)); hm=cc*(ep/2+1/(2j))
    for (a,b),i in pos.items():
        if a and b: Lap[pos[(a-1,b-1)],i]=4*a*b
        if (a+2,b) in pos: h[pos[(a+2,b)],i]=hp; h[pos[(a,b+2)],i]=hm
    I=np.eye(N)
    # operator = A0+n A1+n^2 A2 ; -2[(w+1)-1+n/2-E/2+eps R](n-E) - h[(n-E)^2-2(n-E)]
    B0=w*I-E/2+ep*R
    A2=-I-h; A1=-2*B0+E+h@(2*E+2*I); A0=2*B0@E+Lap-h@(E@E+2*E)
    Z=np.zeros((N,N)); ev,V=sl.eig(np.block([[Z,I],[-A0,-A1]]),np.block([[I,Z],[Z,A2]])); return ev[np.isfinite(ev)]
if __name__=='__main__':
    from trap import cones
    for ep,cc in [(0,0),(0,.1),(2,0),(2,.2),(2,.5),(2,.7),(5,.5),(5,.8),(1,.5)]:
        lo=lambda J:np.sort(run(ep,cc,J,2-2j*ep).real)[:4].round(4).tolist(); print('eps',ep,'c',cc,'k-5',round(cones(ep,cc)[0]-5,5),'lowest Re n: J=18',lo(18),'J=24',lo(24),flush=True)
