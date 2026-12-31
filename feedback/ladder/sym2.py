"""Proof ingredients for: a connection P_1 -> P_-1 exists iff k^2=1/3 (0<k<1)."""
import sympy as sp
t,k,A=sp.symbols('theta k alpha',real=True); fa=A*((t+k)**2+(1-k**2)*(1-A)); ft=k*A*(k*t-1)+t*((t+k)**2-(1+k**2))
nt=sp.factor(sp.solve(ft,A)[0]); na=1+(t+k)**2/(1-k**2); print('theta-nullcline',nt); print('nt-na =',sp.factor(sp.together(nt-na)))
print("theta' at +-1:",sp.factor(ft.subs(t,1)),sp.factor(ft.subs(t,-1)))
l=2*(1+k*t)/(1-k**2); d=sp.symbols('d'); E=sp.expand((fa-sp.diff(l,t)*ft).subs(A,l+d)); 
for s0 in (1,-1): print('P',s0,'mu,nu:',sp.factor(sp.diff(E,d).subs({d:0,t:s0})),sp.factor((ft.subs(A,l+d)).diff(t).subs({d:0,t:s0})))
# hidden: Theta check numerically
q=sp.symbols('q'); s3=sp.sqrt(3); Z=sp.tanh(2*q/s3); u=sp.log(sp.cosh(2*q/s3))/2; ph=s3/2*sp.log(sp.cosh(2*q/s3)); e=(sp.diff(ph,q)+1/s3)/(sp.diff(u,q)+1)-(Z+1/s3)/(1+Z/s3); print('Theta residual',[sp.N(e.subs(q,v),20) for v in (.3,-1.1,2)])
