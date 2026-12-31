"""Self-similar reduction: exact algebra. l=-log t; w'=kap(1-w)+p w(w^2/K+2w-1), p'=-p-p^2 Q, Q=1+2w+w^2/K; S=w(1+2qp)-K."""
import sympy as sp
K,w,p,t=sp.symbols('K w p t',positive=True); q=1-K; Q=1+2*w+w*w/K
dp=-p-p*p*Q; dw=K/q*(1-w)+p*w*(w*w/K+2*w-1); d=lambda F:sp.diff(F,w)*dw+sp.diff(F,p)*dp
S=w*(1+2*q*p)-K; w0=K/(1+2*q*p)
print("S' on S=0:",sp.factor(sp.simplify(d(S).subs(w,w0))))
# zeta, theta in terms of w,p: theta=H=w/k, zeta=(k+q rho H)/(q rho-1), rho=-p
k=sp.sqrt(K); th=w/k; ze=(k-q*p*w/k)/(-q*p-1)
print('(zeta+theta)/(zeta-theta) + S/(w+K) =',sp.simplify((ze+th)/(ze-th)+S/(w+K)))
# mu/(1-mu): g; Z=r^2 A^2/D with A^2/D=((ze+th)/(ze-th))^2: null form A=2 g^{uv}(..), N=.. checked by <dr,dphi>^2-<dr,dr><dphi,dphi>
ru,rv,fu,fv,G=sp.symbols('r_u r_v f_u f_v G'); A=G*(ru*fv+rv*fu);N=2*G*ru*rv;B=2*G*fu*fv; print('A^2/(A^2-NB) null form:',sp.factor(A**2/(A**2-N*B)))
# G=R S/(w+K), R'=pR.  a=G'/G
a=p+d(S)/S-dw/(w+K); num=sp.factor(sp.together(a)); n,de=sp.fraction(num); print("G'/G numerator:",sp.factor(n)); print('denominator:',sp.factor(de))
# exact self-similar mode equation from the master ODE: (G^2 g_xi)_xi=((G^2)_xi+nu^2G^2)g from (P f')'=lam(lam-2)P f, P=e^{2xi}G^2,f=e^{-xi}g
x,nu=sp.symbols('xi nu'); GG=sp.Function('G')(x);g=sp.Function('g')(x);P=sp.exp(2*x)*GG**2;f=sp.exp(-x)*g
print('ODE form check:',sp.simplify(((P*f.diff(x)).diff(x)-(nu**2-1)*P*f)*sp.exp(-x)-((GG**2*g.diff(x)).diff(x)-((GG**2).diff(x)+nu**2*GG**2)*g)))
# substitute p on the boundary parametrization: region 0<p<kap(1-w)/(2w(1+w)), w<1 : p = tau*kap(1-w)/(2w(1+w)), 0<tau<1
tau,s=sp.symbols('tau s',positive=True); n2=sp.factor(n.subs(p,tau*K*(1-w)/(q*2*w*(1+w)))); print('numerator in region (tau):',n2)
