"""Independent test of the identity behind the axial certificates: for random F, d/dt(e^{2pt}E)e^{-2pt} computed directly from (2.1) by quadrature, against the integral of the matrices of axver.py minus the boundary form. Floating point."""
from axver import *
import base as B0
from numpy.polynomial import polynomial as P, chebyshev as Ch
from numpy.polynomial.legendre import leggauss
def test(f,l,ic,seed):
    z=Cert(f); L=l*(l+1); x=L/z.L0; assert x==1 or not z.one; z.setbox(np.array([ic]),1,np.array([0.])); sg=float(z.sgc[0]); rng=np.random.default_rng(seed); F=np.r_[np.zeros(l+1),rng.normal(size=5)]; p=z.p0
    y,w=leggauss(80); s=(1+y)/2; w=w/2
    # direct: F_t=(1-s)F'+p0F+Phi, Phi'=-(L q+kap q mh)F/(4 s^2)
    V=lambda t:(lambda r,m:4/r**2*(L+z.kap*m))(*B0.back(sg,t)); g=B0.cheb(lambda t:V(t)*P.polyval(t,F[2:]),70)*(-.25); d=lambda c,k:Ch.chebder(c,k)*2**k if k else c; yy=2*s-1
    W=[[sum(float(trig(j,z.sgc,1e-9,dt).c[0,0,0])*np.array([float(pp(arb(t)).mid()) for t in s]) for j,pp in zip(z.js,z.w[k])) for dt in (0,1)] for k in range(3)]; mu=float(MU.mid()); tot=0
    for k,kk in ((0,3),(1,2),(2,1)):
        Dk=P.polyval(s,P.polyder(F,kk)); Dt=P.polyval(s,P.polyder(P.polymul([1,-1],P.polyder(F)),kk))+p*Dk+Ch.chebval(yy,d(g,kk-1))*1.; tot+=x**k*np.sum(w*(2*W[k][0]*Dk*Dt+W[k][1]/mu*Dk**2))
    # matrix form
    M=0.; ff=lambda t:np.array([P.polyval(t,F)/t**3,P.polyval(t,P.polyder(F))/t**2,P.polyval(t,P.polyder(F,2))/t,P.polyval(t,P.polyder(F,3))])
    for t,ww in zip(s,w):
        lev,_=matrices(z,base(arb(float(t))),float(t),1e-9,1e-9); v=ff(t); M+=ww/t*sum((x-1)**a*sum(float(q.c[0,0,0])*v[i]*v[j] for (i,j),q in m.items()) for a,m in lev)
    v=ff(1.); bd,_=matrices(z,base(arb(1)),1.,1e-9,1e-9,False,True); M-=sum((x-1)**a*sum(float(q.c[0,0,0])*v[IX[ix][0]]*v[IX[ix][1]] for ix,q in m.items()) for a,m in bd)
    print(f,'l',l,'cell',ic,'direct %.10e  matrices %.10e  relative difference %.1e'%(tot,M,abs(tot/M-1)),flush=True)
for a in (("ax3.npz",4,50,3),("ax3.npz",9,77,4)): test(*a)
