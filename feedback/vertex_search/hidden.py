"""Closed trapped spheres in the exterior of g_j and g_eps, slice eta=1 (collapse eta->0).
Surface of revolution, normal nu=sin(al) e_rho+cos(al) e_zeta, al=al(rho), 0 at the axis, pi/2 at rho1 where a cylinder of any height is attached.
theta_+ = (1/sqrt(grr)) [W_r/W sin al + al' cos al - (c_ff + sin^2 al c_zz + cos^2 al c_rr)], c=d_eta of half logs, c_ff+c_zz=W_eta/W.
theta_- has the opposite sign of the H part, so it is negative where H>=0."""
import numpy as np
def gj(j):
    a=-np.sqrt(2-1/j)
    def f(r):
        u,v=1-r,1+r; S=u**j+v**j; Se=j*(u**(j-1)+v**(j-1)); W=v**(2*j)-u**(2*j); We=2*j*(v**(2*j-1)-u**(2*j-1)); Wr=2*j*(v**(2*j-1)+u**(2*j-1))
        czz=a*Se/S; cff=-a*Se/S+We/W; crr=(a*a-a)*Se/S; return Wr/W,We/W,cff+crr
    return f
def ge(e):
    def f(r,d=1e-5):
        def L(n):
            G=n**4+e*e*r**4; H=n*n+e*e*r*r; A=e*r*r*n*n*(r*r-n*n)/H; return .5*np.log(H/G*A*A+r*r*n*n*G/H),.5*np.log(G)
        p,m=L(1+d),L(1-d); return 1/r,1.,(p[0]-m[0]+p[1]-m[1])/(2*d)
    return f
def run(f,name,frac=.5):
    # with q=sin(al): W_r/W q + q' = frac-limited; q' = frac*(cos^2 disc + q^2 We - q Wr/W), need margin>0
    r=1e-4; f0=f(r); disc=f0[2]; k=frac*disc/4; q=k*r; h=1e-3; mn=9; mm=9
    while q<1 and r<1e4:
        def rhs(r,q):
            wr,we,d=f(r); m=(1-q*q)*d+q*q*we-q*wr; return frac*min(m,4*k) if r<.8 else frac*m, m
        k1,m=rhs(r,q); k2,_=rhs(r+h/2,q+h/2*k1); q+=h*k2; r+=h; mm=min(mm,m); h=1e-3*max(1,r)
        if m<=0: return print(name,'fails at rho=%.3f sin al=%.3f margin %.2e'%(r,q,m))
    wr,we,d=f(r); print(name,'al=pi/2 at rho1=%.4f (N equator at rho=1); min margin %.3f; cylinder: W_eta/W-W_rho/W=%.4f>0; disc contraction on axis %.3f'%(r,mm,we-wr,disc))
for j in range(1,9): run(gj(j),f'g_{j}')
for e in (.1,.3,.6,1,2,5,20): run(ge(e),f'g_eps={e}')
