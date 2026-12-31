"""Exact identities used in CONE_THEOREM.md (sympy). Prints True for each."""
import sympy as S
a,t,z,k_,B,x=S.symbols('a theta zeta kappa B x'); y=1+a; ok=lambda n,e:print('%-62s'%n,S.simplify(S.expand(e))==0)
# R2 Theorem 1
W=1-3*a+y*t**2; Q=3*(1-a)**2/y+y*(t+2*z/y)**2
ok('R2 (2.3): F+(1-a)F=B+S',4*t*(a*t+z)-4/y**2*y*(a-z**2)+(1-a)*(2*t**2+4/y)-W-Q); ok('R2 step 2',(1-a)**2+y*(t**2-a)-W)
# LE=-2aE for E=K log(1+a)-(a-kappa^2), with KL=K log(1+a) as a free symbol
KL=S.Symbol('KL'); LE=2*t*(a*t-k_)-y*KL+(1-a)*(t**2-a+KL)-y*(t**2-a)+2*k_*(t-a*k_); ok('L E = -2a E',LE+2*a*(KL-a+k_**2))
# deviation equations
r,c,e,dr,dc,de,Tt=S.symbols('rho chi eta dr dc de T'); P=t**2-k_**2
Lc=lambda r,c:r-2*t*r*c+c-y*k_; Le=lambda r,e:-y+y*e-2*t*r*e; Kr=lambda r,c,e:-r-c+2*k_*r*c+y*t-e*Tt+P*r*e
ok('delta chi',Lc(r+dr,c+dc)-Lc(r,c)-((1-2*t*r)*dc+(1-2*t*c)*dr-2*t*dr*dc)); ok('delta eta',Le(r+dr,e+de)-Le(r,e)-((y-2*t*r)*de-2*t*e*dr-2*t*dr*de))
ok('delta rho',Kr(r+dr,c+dc,e+de)-Kr(r,c,e)-((-1+2*k_*c+P*e)*dr+(2*k_*r-1)*dc+(P*r-Tt)*de+2*k_*dr*dc+P*dr*de))
# ratios from the linear equations: tau=rho m, khat=chi m, k=eta m
m=S.Symbol('m'); Km=y*m-2*k_*c*m-P*e*m; Kt=a*r*m-c*m+y*t*m-Tt*e*m; Lm=2*t*r*m-y*m
ok('K rho',(Kt-r*Km)/m-Kr(r,c,e)); ok('L chi',((r*m-a*c*m-y*k_*m)-c*Lm)/m-Lc(r,c)); ok('L eta',(-y*m-e*Lm)/m-Le(r,e))
