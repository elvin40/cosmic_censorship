"""Independent symbolic check, abstract functions (no polynomials, no truncation)."""
import sympy as sp
u,r=sp.symbols('u r',positive=True)
# A. field equations -> (2.1). metric -g gb du^2 -2 g du dr + r^2 dOmega; unknown phi(u,r), g, gb
g,b,f=[sp.Function(n)(u,r) for n in('g','b','f')]
th=sp.symbols('th'); X=[u,r,th,sp.symbols('ph')]
G=sp.Matrix([[-g*b,-g,0,0],[-g,0,0,0],[0,0,r**2,0],[0,0,0,r**2*sp.sin(th)**2]]);Gi=G.inv()
Ga=[[[sum(Gi[a,d]*(G[d,m].diff(X[n])+G[d,n].diff(X[m])-G[m,n].diff(X[d])) for d in range(4))/2 for n in range(4)] for m in range(4)] for a in range(4)]
Ric=lambda m,n:sp.simplify(sum(Ga[a][m][n].diff(X[a])-Ga[a][m][a].diff(X[n])+sum(Ga[a][a][d]*Ga[d][m][n]-Ga[a][n][d]*Ga[d][m][a] for d in range(4)) for a in range(4)))
print('R_rr      =',Ric(1,1)); print('R_thth    =',Ric(2,2))   # => g_r = r g f_r^2, (r b)_r = g
sq=g*r**2; box=sum((sq*Gi[m,n]*f.diff(X[n])).diff(X[m]) for m in(0,1) for n in(0,1))
h=(r*f).diff(r)
evo=2*h.diff(u)-b*h.diff(r)-(g-b)*f.diff(r)                      # (2.1) with h-hb=r f_r
print('box + r*(2.1) =',sp.simplify((box+r*evo).expand().subs(b.diff(r),(g-b)/r).doit()))
# B. source identities with y,Y,p,w abstract: rY'=3(y-Y), rp'=w-2p, gb'=2q
y,Y,p,w=[sp.Function(n)(r) for n in('y','Y','p','w')]
S=lambda e:sp.simplify(e.doit().subs(Y.diff(r),3*(y-Y)/r).doit().subs(p.diff(r),(w-2*p)/r).doit().subs(Y.diff(r),3*(y-Y)/r).subs(p.diff(r),(w-2*p)/r))
d=lambda e:S(e.diff(r))
q=r*Y/6;E=(y-Y)/2;c=w.diff(r);s=c.diff(r)
Dw=d(q*r*p)+q*w;print('w ',S(Dw-(2*q*w+E*r*p)))
J=(y-2*Y/3)*w+(y-Y)*w/2+r*p*y.diff(r)/2-2*(y-Y)*p
Dc=d(2*q*w+E*r*p)+q*c;print('chi ',S(Dc-(3*q*c+J)))
D=(y-Y)/r;Jp=w*(2*y.diff(r)-sp.Rational(11,2)*D)+(3*y/2-7*Y/6)*c+r*p*y.diff(r,2)/2+p*(-sp.Rational(5,2)*y.diff(r)+10*D)
Ds=d(3*q*c+J)+q*s;print('psi ',S(Ds-(4*q*s+3*(y/2-Y/3)*c+Jp)))
