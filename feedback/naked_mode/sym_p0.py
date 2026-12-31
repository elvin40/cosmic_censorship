"""Exact check: in the terms without powers of t (p=0, w=1+c s, s=t^kappa) the equation
D^2 g + 2a Dg + (a/q) g - mu^2 g = 0, a = D log[(w-K)/(w+K)], has the solution g = t^mu (1+b s)(...)/(w-K).
So gamma can have poles only from (0,1) among the exponents (0,j)."""
import sympy as sp
K,c,s,mu,b=sp.symbols('K c s mu b'); q=1-K; ka=K/q
D=lambda f: ka*s*sp.diff(f,s)          # D = t d/dt on functions of s
w=1+c*s; a=sp.simplify(D(w)/(w-K)-D(w)/(w+K))
sol=[]
for den in (w-K,):
    f=(1+b*s)/den
    E=D(D(f))+2*mu*D(f)+2*a*(D(f)+mu*f)+a/q*f
    n=sp.numer(sp.together(E)); P=sp.Poly(sp.expand(n),s); cs=[sp.factor(x) for x in P.all_coeffs()]
    r=sp.solve(cs[-1] if cs[-1]!=0 else cs[-2],b); print('coefficients',cs); print('b =',[sp.factor(x) for x in r]); print('residual',[sp.simplify(sp.factor(x.subs(b,r[0]))) for x in cs])
