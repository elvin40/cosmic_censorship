"""(1) K=0.576: rate at eps_c of form.py; (2) response law q' = (1+a)q - 2 zeta dzeta_eps + (1-eps) b(psi,chi) on polynomials, by differentiating Q_t in t."""
from common import *; from scipy.interpolate import make_interp_spline as mis
s=BG('K0.5761341',8,8,12,.1)
for e in (.8651,.86525,.8654): A=s.L0[0]+e*s.Bk[0]; print('K=0.576 eps %.5f leading rate %.6f'%(e,np.linalg.eigvals((A-A[0])[1:,1:]).real.max()))
for a in (('s1el',200,7,12,.05),('s2a',200,10,12,.03)):
    s=BG(*a); o=s.o; x=o.x; P=np.array([x**j for j in range(8)]).T; q=np.array([s.Q(i)@P for i in range(s.m+1)]); dq=mis(s.ts,q,k=7).derivative()(s.ts); r=[];sz=[]
    for i in range(s.m//8,s.m,s.m//8):
        chi=s.f[i]+x*np.where(s.B[i]-x>=0,o.D@s.hs[i],o.DL@s.hs[i])
        for e in (0.,.4,1.):
            L=s.L0[i]+e*s.Bk[i]; lhs=dq[i]+s.Q(i)@L@P; rhs=(1+s.a[i])*q[i]+2*s.z[i]*(s.mean@L@P)+(1-e)*(chi@s.b(i)@P); r.append(abs(lhs-rhs).max()); sz.append(abs(lhs).max())
    print(a,'response law for eps 0,0.4,1: max defect %.1e, size %.2f'%(max(r),max(sz)))
