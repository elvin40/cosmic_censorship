"""Gauge modes on Kasner: L_X g, wave gauge condition, rate from [K,X]=-lam X."""
import sympy as sp
t,x,y,z=X=sp.symbols('t x y z',positive=True); u=sp.symbols('u',positive=True); D=1+u+u*u
p=[-u/D,(1+u)/D,u*(1+u)/D]; g=sp.diag(-1,*[t**(2*q) for q in p]); gi=g.inv()
Gam=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
K=[t]+[(1-q)*s for q,s in zip(p,X[1:])]
def lie(V): return sp.Matrix(4,4,lambda a,b: sum(V[c]*sp.diff(g[a,b],X[c])+g[c,b]*sp.diff(V[c],X[a])+g[a,c]*sp.diff(V[c],X[b]) for c in range(4)))
def div(h):
    tr=sum(gi[a,a]*h[a,a] for a in range(4)); o=[]
    for b in range(4):
        e=sum(gi[a,a]*(sp.diff(h[a,b],X[a])-sum(Gam[c][a][a]*h[c,b]+Gam[c][a][b]*h[a,c] for c in range(4))) for a in range(4))
        o.append(sp.simplify(e-sp.diff(tr,X[b])/2))
    return o
def br(V): return [sum(K[b]*sp.diff(V[a],X[b])-V[b]*sp.diff(K[a],X[b]) for b in range(4)) for a in range(4)]
F={'d_x (Killing)':[0,1,0,0],'z d_x':[0,z,0,0],'y d_x':[0,y,0,0],'z d_y':[0,0,z,0],'d_t':[1,0,0,0],'x d_z':[0,0,0,x],'z^2 d_x':[0,z*z,0,0],'t^(-2p3) d_z':[0,0,0,t**(-2*p[2])],'t^(-2p1) d_x':[0,t**(-2*p[0]),0,0]}
for n,V in F.items():
    V=list(map(sp.sympify,V)); b=br(V); i=[j for j in range(4) if V[j]!=0][0]; lam=sp.factor(sp.simplify(-b[i]/V[i])); h=lie(V)
    print(f'{n:14s} rate {lam}  at u=1: {lam.subs(u,1)}, u=2: {lam.subs(u,2)};  L_X g=0: {sp.simplify(h)==sp.zeros(4)};  wave gauge defect {div(h)}')
r=(u*u+2*u)/D; s=sp.solve(sp.diff(r,u),u); print('max of rate(z d_x): u =',s,' value',[sp.simplify(sp.radsimp(r.subs(u,a))) for a in s])
