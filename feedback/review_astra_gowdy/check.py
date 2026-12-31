# independent checks: algebra of 54.2-54.3, tidal lemma of 49, exact local true spike curvature
import sympy as sp, mpmath as mp, random
# 1 Kasner exponents, curvature-difference identity
v=sp.symbols('v'); n=[v**2-1,2*(1-v),2*(1+v)]
assert sp.expand(sum(n)-(v**2+3))==0 and sp.expand(sum(x**2 for x in n)-(v**2+3)**2)==0
print('coincidences', [sp.solve(n[i]-n[j],v) for i,j in((0,1),(0,2),(1,2))])
# 2 inversion identity (54.2) for a generic derivation
A,B,dA,dB=sp.symbols('A B dA dB',real=True); U=sp.exp(A)*B
P1=A+sp.log(B**2+sp.exp(-2*A)); Q1=B/(B**2+sp.exp(-2*A))
d=lambda f: sp.diff(f,A)*dA+sp.diff(f,B)*dB
assert sp.simplify(sp.exp(P1)*d(Q1)-(2*U*dA+(1-U**2)*sp.exp(A)*dB)/(1+U**2))==0
# 3 first-order system from Gowdy (2),(3)
X,Y,Z,W,DZF,DWF=sp.symbols('X Y Z W FZ FW')
tau,th=sp.symbols('tau theta',real=True)
P=sp.Function('P')(tau,th);Q=sp.Function('Q')(tau,th)
D=lambda f:sp.diff(f,tau); F=lambda f:sp.exp(-tau)*sp.diff(f,th)
x,y,z,w=D(P),sp.exp(P)*D(Q),F(P),sp.exp(P)*F(Q)
Ptt=sp.exp(-2*tau)*sp.diff(P,th,2)+sp.exp(2*P)*(D(Q)**2-F(Q)**2)
Qtt=sp.exp(-2*tau)*sp.diff(Q,th,2)-2*(D(P)*D(Q)-F(P)*F(Q))
S=lambda e: sp.simplify(e.subs(sp.diff(P,tau,2),Ptt).subs(sp.diff(Q,tau,2),Qtt).doit())
assert all(S(e)==0 for e in (D(x)-F(z)-y**2+w**2, D(y)-F(w)+x*y-z*w, D(z)-F(x)+z, D(w)-F(y)-(x-1)*w+z*y))
# 4 exact local true spike: A=tau-log(2cosh(tau/2)), B=theta -> Inv -> Ernst. Ricci and Kretschmann
A=tau-sp.log(2*sp.cosh(tau/2)); B=th
assert sp.simplify(sp.diff(A,tau,2)+sp.exp(2*A-2*tau))==0
P1=A+sp.log(B**2+sp.exp(-2*A)); Q1=B/(B**2+sp.exp(-2*A))
Pe=tau-P1; Qt=-sp.exp(-2*Pe)*sp.diff(Q1,th); Qh=-sp.exp(-2*(Pe-tau))*sp.diff(Q1,tau)
print('Q integrable', sp.N((sp.diff(Qt,th)-sp.diff(Qh,tau)).subs({tau:1.3,th:.4}),20))
L=sp.Function('L')(tau,th); a1,a2=sp.symbols('x1 x2'); co=[tau,th,a1,a2]
g=sp.zeros(4); g[0,0]=-sp.exp((tau-L)/2-2*tau); g[1,1]=sp.exp((tau-L)/2)
g[2,2]=sp.exp(-tau+P); g[2,3]=g[3,2]=sp.exp(-tau+P)*Q; g[3,3]=sp.exp(-tau)*(sp.exp(P)*Q**2+sp.exp(-P))
gi=sp.simplify(g.inv())
G=[[[sum(gi[i,l]*(sp.diff(g[l,j],co[k])+sp.diff(g[l,k],co[j])-sp.diff(g[j,k],co[l])) for l in range(4))/2 for k in range(4)] for j in range(4)] for i in range(4)]
def Rm(i,j,k,l): return sp.diff(G[i][j][l],co[k])-sp.diff(G[i][j][k],co[l])+sum(G[i][k][m]*G[m][j][l]-G[i][l][m]*G[m][j][k] for m in range(4))
R={(i,j,k,l):Rm(i,j,k,l) for i in range(4) for j in range(4) for k in range(4) for l in range(4)}
Lt=sp.diff(Pe,tau)**2+sp.exp(-2*tau)*sp.diff(Pe,th)**2+sp.exp(2*Pe)*(Qt**2+sp.exp(-2*tau)*Qh**2)
Lh=2*(sp.diff(Pe,tau)*sp.diff(Pe,th)+sp.exp(2*Pe)*Qt*Qh)
rep={}
for f,ft,fh in((P,sp.diff(Pe,tau),sp.diff(Pe,th)),(Q,Qt,Qh),(L,Lt,Lh)):
    rep[sp.diff(f,tau,2)]=sp.diff(ft,tau);rep[sp.diff(f,tau,th)]=sp.diff(ft,th);rep[sp.diff(f,th,2)]=sp.diff(fh,th);rep[sp.diff(f,tau)]=ft;rep[sp.diff(f,th)]=fh
mp.mp.dps=60
sy={k:sp.Symbol('s%d'%i) for i,k in enumerate(list(rep)+[P,Q,L])}
order=sorted(sy,key=lambda e:-sp.count_ops(e) if e.has(sp.Derivative) else 1)
order=[k for k in rep]+[P,Q,L]
def sub(e): return e.subs([(k,sy[k]) for k in order])
args=[tau]+[sy[k] for k in order]
Rn={k:sp.lambdify(args,sub(e),'mpmath') for k,e in R.items() if e!=0}; gn=sp.lambdify(args,sub(g),'mpmath')
vals=[sp.lambdify((tau,th),e,'mpmath') for e in list(rep.values())+[Pe]]
def curv(t0,h0):
    a=[t0]+[f(t0,h0) for f in vals]+[mp.mpf(0),t0]   # Q=0 and L=tau normalisation at the point => s=t
    M=gn(*a); Mi=M**-1
    r=lambda i,j,k,l: Rn[(i,j,k,l)](*a) if (i,j,k,l) in Rn else mp.mpf(0)
    Ru=[[[[r(i,j,k,l) for l in range(4)]for k in range(4)]for j in range(4)]for i in range(4)]
    # orthonormal: at Q=0 metric diagonal
    e=[mp.sqrt(abs(M[i,i])) for i in range(4)]
    O=lambda i,j,k,l: Ru[i][j][k][l]*e[i]/(e[j]*e[k]*e[l])   # frame components R^i_jkl
    s=[-1,1,1,1]
    Ric=max(abs(sum(O(i,j,i,l) for i in range(4))) for j in range(4) for l in range(4))
    K=sum(O(i,j,k,l)**2*s[i]*s[j]*s[k]*s[l] for i in range(4) for j in range(4) for k in range(4) for l in range(4))
    return Ric*mp.exp(-2*t0),K*mp.exp(-4*t0)   # rescaled by s=t
def Kk(v):
    p=[(v*v-1)/(v*v+3),2*(1-v)/(v*v+3),2*(1+v)/(v*v+3)];T=4/(v*v+3)
    return 4*(sum((q*(1-q))**2 for q in p)+sum((p[i]*p[j])**2 for i in range(3) for j in range(i)))/T**4
print('Kasner s^4K: v=1.5',Kk(mp.mpf('1.5')),' v=.5',Kk(mp.mpf('.5')),' v=1',Kk(mp.mpf(1)))
for k in(2,4,8,16):
    t=mp.mpf(10)**-k;T0=-mp.log(t)
    print(k,[(nm,mp.nstr(curv(T0,h)[0],3),mp.nstr(curv(T0,h)[1],10)) for nm,h in(('0',mp.mpf(0)),('t',t),('sqrt t',mp.sqrt(t)),('.05',mp.mpf('.05')))])
# 5 tidal lemma: scalar restriction of D to n-perp holds only at the isolated predicted directions
import numpy as np
from scipy.optimize import minimize
for vv in(.5,1.5):
    p=np.array([vv*vv-1,2*(1-vv),2*(1+vv)])/(vv*vv+3);D0=np.diag(p*(1-p));o=np.argsort(np.diag(D0))
    def dev(n):
        n=n/np.linalg.norm(n);q=np.linalg.svd(n[None])[2][1:];m=q@D0@q.T;return ((m-np.eye(2)*np.trace(m)/2)**2).sum()
    S=set()
    for _ in range(60):
        r=minimize(dev,np.random.randn(3),method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-22,maxiter=4000))
        if r.fun<1e-14: S.add(tuple(np.round(np.abs(r.x/np.linalg.norm(r.x))[o],4)))
    d=np.sort(np.diag(D0));print(vv,'zero-tidal dirs (sorted axes)',S,'pred ratio^2',(d[1]-d[0])/(d[2]-d[1]))
