# g = eta/r^2, r^2=t^2+x^2+y^2+z^2 near the removed point q=0 (report Section 5), and surface gravities near extremality
import sympy as sp
X=t,x,y,z=sp.symbols('t x y z',real=True); r2=t*t+x*x+y*y+z*z
eta=sp.diag(-1,1,1,1); g=eta/r2; gi=eta*r2; n=4; R4=range(4)
G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in R4)/2 for c in R4] for b in R4] for a in R4]
def Rm(a,b,c,d): return sp.diff(G[a][b][d],X[c])-sp.diff(G[a][b][c],X[d])+sum(G[a][c][e]*G[e][b][d]-G[a][d][e]*G[e][b][c] for e in R4)
R=[[[[sp.simplify(Rm(a,b,c,d)) for d in R4] for c in R4] for b in R4] for a in R4]
# g is diagonal
K=sp.factor(sp.simplify(sum(R[a][b][c][d]**2*g[a,a]*gi[b,b]*gi[c,c]*gi[d,d] for a in R4 for b in R4 for c in R4 for d in R4)))
Ric=sp.Matrix(4,4,lambda b,d: sp.simplify(sum(R[a][b][a][d] for a in R4)))
print("Kretschmann:",K)
l=sp.symbols('l'); assert sp.simplify(K.subs({v:l*v for v in X},simultaneous=True)-K)==0; print("scale invariant: ok")
a=sp.symbols('a',positive=True); k=sp.Matrix([1,1,0,0])
ray=sp.simplify((k.T*Ric*k)[0]); print("Ric(k,k), k=(1,1,0,0):",sp.factor(ray)); print("on the cone t=x:",sp.simplify(ray.subs({t:a,x:a,y:0,z:0})))
print("conformal factor times radius on cone:",sp.simplify((x/sp.sqrt(r2)).subs({t:a,x:a,y:0,z:0})))
S=sp.Matrix(X); L=sp.Matrix(4,4,lambda i,j: sp.simplify(sum(S[c]*sp.diff(g[i,j],X[c]) for c in R4)+2*g[i,j])); assert L==sp.zeros(4); print("dilation is a Killing field: ok")
# Reissner-Nordstroem-de Sitter: f=(r-rm)(r-rp)(rc-r)(r+rm+rp+rc)*La/(3r^2), La/3=1/(sum), rc=1
def kap(rm,rp,rc=1.):
    s=rm*rm+rp*rp+rc*rc+rm*rp+rm*rc+rp*rc; ro=[rm,rp,rc,-(rm+rp+rc)]
    f=lambda i:abs(sp.prod([ro[i]-ro[j] for j in range(4) if j!=i])/(2*s*ro[i]**2)); return [float(f(i)) for i in range(3)]
for rm in (.1,.25,.29,.299): print("r-=%.3f r+=0.3 rc=1  kappa_-,kappa_+,kappa_c = %.4f %.4f %.4f"%((rm,)+tuple(kap(rm,.3))))
