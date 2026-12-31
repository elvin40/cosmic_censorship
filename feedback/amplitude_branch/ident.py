"""Checks: b=-Cov_G; omega law for every eps; response law with (1-eps) b(psi,chi); static energy law. usage ident.py NAME M NE K EPS"""
from common import *
a=sys.argv; s=BG(a[1],int(a[2]),int(a[3]),int(a[4]),float(a[5])); o=s.o; x=o.x; P=np.array([x**j for j in range(8)]).T; y=s.mean; n=lambda M:abs(P.T@M@P).max(); out=[]
for i in range(0,s.m,max(1,s.m//8)):
    m1=y@s.Bk[i]; b0=s.Bk[i].T@s.Om-np.outer(m1,y)                        # omega(Bk p,q)-y(q) m(Bk p)
    r=[n(b0-s.b(i)),n(s.b(i))]
    for e in (0,.37,1.): L=s.L0[i]+e*s.Bk[i]; r.append(n(L.T@s.Om+s.Om@L-2*s.Om+np.outer(y,y@L)-np.outer(y@L,y)))
    for e in (0,.37,1.):
        L=s.L0[i]+e*s.Bk[i]; K=s.Om@L; K=-(K+K.T)/2 ; r.append(n(K-(np.outer(y,y@L)+np.outer(y@L,y))/2+np.outer(y,y)-s.F(i,e)))      # omega(L p,p)-y y'+y^2=F
    chi=s.f[i]+x*np.where(s.B[i]-x>=0,o.D@s.hs[i],o.DL@s.hs[i]); r.append(abs((s.Q(i)-(s.th[i,-1]+s.z[i])*y+s.Om@chi)@P).max()); out.append(r)
print(a[1:],'residual L0h-N %.0e | max over 8 phases: b vs -Cov %.1e (size %.1e) | omega law eps 0,.37,1: %.1e %.1e %.1e | F=omega(Lp,p)-yy\'+y^2 eps 0,.37,1: %.1e %.1e %.1e | q=(th+z)y-omega(psi,chi): %.1e'%((abs(np.einsum('ijk,ik->ij',s.L0,s.hs)-s.f).max(),)+tuple(np.array(out).max(0))),rss())
