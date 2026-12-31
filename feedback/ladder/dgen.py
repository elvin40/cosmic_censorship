"""D dimensions, n=D-2, Ric=n dphi dphi. CSS ansatz u=-x+U(q), w=-x+W(q), phi=-k x+P(q), X=U', Y=P'.
X'=1-X^2-Y^2-k^2+2kXY, Y'=n(k-XY), W'=kY, (n-1)e^{2(W-U)}=(n-1)(1-X^2)+Y^2+k^2-2kXY. Plateau states (X,Y)=+-(k,1)."""
import sympy as sp, numpy as np
from scipy.optimize import brentq
n,k,X,z,q,xi=sp.symbols('n k X z q xi',positive=True)
fx=1-X**2-X**2/k**2-k**2+2*X**2; fy=n*(k-X**2/k); print('line Y=X/k invariant iff 0 =',sp.factor(sp.simplify(fy-fx/k)))
E=((n-1)*(1-X**2)+X**2/k**2+k**2-2*X**2)/(n-1); print('e^{2(W-U)} at k^2=1/(n+1):',sp.factor(sp.simplify(E.subs(k,1/sp.sqrt(n+1)))))
# full Ricci check for D=4,5,6,7 of r^2=e^{-2x}cosh(nkq)^{2/n}, ds^2=r^2[n^2/(n^2-1)(-dq^2+dx^2)+dOmega_n]
for N in (2,3,4,5):
    K=1/sp.sqrt(N+1); qq,x=sp.symbols('q x',real=True); th=sp.symbols('t1:%d'%(N+1),real=True); u=-x+sp.log(sp.cosh(N*K*qq))/N; ph=-K*x+sp.log(sp.cosh(N*K*qq))/(N*K); C=sp.Rational(N*N,N*N-1); u_=lambda *a:sp.diff(u,*a); w=u+sp.log(C)/2; w_=lambda *a:sp.diff(w,*a); p_=lambda *a:sp.diff(ph,*a)
    # warped product: R_ab = R2_ab - n (nabla_a nabla_b r)/r ; R_theta = (n-1) - r box r - (n-1)|dr|^2
    Rqq=(u_(qq)*0)+(w_(x,2)-w_(qq,2))-N*(u_(qq,2)+u_(qq)**2-w_(qq)*u_(qq)-w_(x)*u_(x)); Rxx=(w_(qq,2)-w_(x,2))-N*(u_(x,2)+u_(x)**2-w_(qq)*u_(qq)-w_(x)*u_(x)); Rqx=-N*(sp.diff(u,qq,x)+u_(qq)*u_(x)-w_(qq)*u_(x)-w_(x)*u_(qq))
    Rt=(N-1)-(1/C)*((-u_(qq,2)-u_(qq)**2+u_(x,2)+u_(x)**2)+(N-1)*(-u_(qq)**2+u_(x)**2)); e=[Rqq-N*p_(qq)**2,Rxx-N*p_(x)**2,Rqx-N*p_(qq)*p_(x),Rt,p_(qq,2)-p_(x,2)+N*(u_(qq)*p_(qq)-u_(x)*p_(x))]
    print('D',N+2,'Einstein and wave equations:',[sp.simplify(v.rewrite(sp.exp))==0 for v in e])
# rates of d=1-F^2 on the cone where d=0.1, per unit t=-log r_C, against notes/EVEN_SPACING.md (nmoinvaz)
for N,m in ((2,'n=3,4 (ours) see cmp'),(5,'-6.11 (sol 5)'),(6,'-6.24, -6.46 (sol 5, 6)'),(6.5,'-6.18, -6.51'),(8,'-6.32 (sol 6)')):
    K=1/np.sqrt(N+1); F=lambda z:(z-K)/(1-K*z); d=lambda z:1-F(z)**2; r=lambda z:(-2*z/(1-z*z)+2*K/(1-K*z))*N*K*(1-z*z)/(1-K*z); zs=[brentq(lambda z:d(z)-.1,-1+1e-12,K),brentq(lambda z:d(z)-.1,K,1-1e-12)]
    print('D=%g: rates at d=0.1: leaving %.2f arriving %.2f ; asymptotic %.3f %.3f ; published arriving'%(N+2,r(zs[0]),r(zs[1]),2/K-2,-2/K-2),m)
