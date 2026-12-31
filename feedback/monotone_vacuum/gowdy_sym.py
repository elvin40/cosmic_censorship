"""Gowdy, area time: g=t^(-1/2)e^(l/2)(-dt^2+dth^2)+t(e^P dx^2+2e^P Q dxdy+(e^P Q^2+e^-P)dy^2)."""
import sympy as sp
t,x,y,z=sp.symbols('t theta x y',positive=True); P,Q,l=[sp.Function(n)(t,x) for n in('P','Q','l')]
A2=t**sp.Rational(-1,2)*sp.exp(l/2)
g=sp.Matrix([[-A2,0,0,0],[0,A2,0,0],[0,0,t*sp.exp(P),t*sp.exp(P)*Q],[0,0,t*sp.exp(P)*Q,t*(sp.exp(P)*Q**2+sp.exp(-P))]])
X=[t,x,y,z]
def ric(g,X):
    n=len(X);gi=sp.simplify(g.inv());R=range(n)
    G=[[[sp.simplify(sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in R)/2) for c in R] for b in R] for a in R]
    return gi,sp.Matrix(n,n,lambda b,c:sp.expand(sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in R) for a in R)))
d=sp.diff; e2=sp.exp(2*P)
lt=t*(d(P,t)**2+d(P,x)**2+e2*(d(Q,t)**2+d(Q,x)**2)); lx=2*t*(d(P,t)*d(P,x)+e2*d(Q,t)*d(Q,x))
Ptt=d(P,x,2)-d(P,t)/t+e2*(d(Q,t)**2-d(Q,x)**2); Qtt=d(Q,x,2)-d(Q,t)/t-2*(d(P,t)*d(Q,t)-d(P,x)*d(Q,x))
def on(e):
    e=e.subs({d(l,t,2):d(lt,t),d(l,x,2):d(lx,x),d(l,t,x):d(lt,x)}).doit()
    e=e.subs({d(l,t):lt,d(l,x):lx}).doit()
    return sp.simplify(e.subs({d(P,t,2):Ptt,d(Q,t,2):Qtt}))
gi,R4=ric(g,X); print("Ric on shell:",R4.applyfunc(on)==sp.zeros(4,4),flush=True)
h=g[1:,1:]; hi,R3=ric(h,X[1:]); Rs=on(sp.simplify(sum(hi[a,b]*R3[a,b] for a in range(3) for b in range(3))))
N=sp.sqrt(A2); vol=N*t; Hub=d(sp.log(vol),t)/N/3
e=t*lt
print("12 H sqrt(h) - (t l_t+3):",sp.simplify(12*Hub*vol-(t*d(l,t)+3)))
print("d_t(t l_t) - 2t(P_x^2+e^2P Q_x^2) - d_x(t l_x):",sp.simplify((d(e,t).subs({d(P,t,2):Ptt,d(Q,t,2):Qtt})-2*t*(d(P,x)**2+e2*d(Q,x)**2)-d(t*lx,x)).expand()))
Lap=d(t*d(N,x)/N,x)/vol   # Laplacian of N(theta) on the slice: sqrt h h^{xx}=t/N
print("d_t(H sqrt h) - (Lap N - R N)sqrt h/3:",on(d(Hub*vol,t)-(Lap-Rs*N)*vol/3))
