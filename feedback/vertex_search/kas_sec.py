"""Independent check in Kasner (-1,2,2)/3 without the solver: sections of N given by t(alpha)=exp(sigma), exact null geodesics of N.
theta of the outgoing null normal from the mean curvature vector H (kasner_mass.py)."""
import sys; sys.path.insert(0,'../center')
import numpy as np
from kasner_mass import coneO,hawking,D
from scipy.optimize import minimize
def cut(al,t):
    # N is invariant under t->mu t, x->mu^{4/3}x, r->mu^{1/3} r; label = direction at t=1
    _,_,x1,r1=coneO(len(al)); return t,x1*t**(4/3),r1*t**(1/3)
def theta(n,sig,A0=None):
    al=(np.arange(n)+.5)*np.pi/n; _,_,x1,r1=coneO(n); t,x,r=cut(al,np.exp(sig((x1/1.2)/np.hypot(x1/1.2,r1/4.8))))   # argument: cosine of the solver angle
    d=lambda f,p:D(f,p); T1,X1,R1=d(t,1),d(x,1),d(r,-1); T2,X2,R2=d(T1,-1),d(X1,-1),d(R1,1); a=t**(-2/3); b=t**(4/3)
    G=lambda A,B:-A[0]*B[0]+a*A[1]*B[1]+b*A[2]*B[2]; e=(T1,X1,R1); gaa=G(e,e); gpp=b*r*r
    A=(T2+(-1/3)*t**(-5/3)*X1**2+(2/3)*t**(1/3)*R1**2, X2-2/3/t*T1*X1, R2+4/3/t*T1*R1); B=(2/3*t**(1/3)*r**2,0*r,-r)
    H=[A[i]/gaa+B[i]/gpp for i in range(3)]; c=G(H,e)/gaa; H=[H[i]-c*e[i] for i in range(3)]
    # normal plane basis: T-like m0 and m1 (covector construction): project d_t and radial vector
    def proj(v): q=G(v,e)/gaa; return [v[i]-q*e[i] for i in range(3)]
    m0=proj((1+0*t,0*t,0*t)); m0=[u/np.sqrt(-G(m0,m0)) for u in m0]
    m1=proj((0*t,R1,-X1)); q=G(m1,m0); m1=[m1[i]+q*m0[i] for i in range(3)]; s=np.sqrt(G(m1,m1)); m1=[u/s for u in m1]
    m1=[u*np.sign(m1[1]*x+m1[2]*r) for u in m1]                     # outward
    # collapse direction t->0: future = -m0. L_out=-m0+m1 , L_in=-m0-m1 ; theta=-G(H,L)
    out=[-m0[i]+m1[i] for i in range(3)]; inn=[-m0[i]-m1[i] for i in range(3)]
    return al,-G(H,out),-G(H,inn),gaa.min()
if __name__=='__main__':
    P=np.polynomial.legendre.legval
    for n in (64,128,256):
        al,o,i,g=theta(n,lambda u:0*u); print(n,'t=const: outer min %.6f max %.6f; inner max %.4f'%(o.min(),o.max(),i.max()))
        for q in ([0,0,.6824,0,.2985,0,.0723,0,.0075],[0,0,.68,0,.3,0,.07]):
            al,o,i,g=theta(n,lambda u:P(u,q)); print(n,q,'outer min %.6f max %.6f; inner max %.4f; spacelike %s'%(o.min(),o.max(),i.max(),g>0))
