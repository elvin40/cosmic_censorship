"""Polarized plane waves. psi''=-h^2 psi, psi(0)=1, psi'(0)=0, h piecewise constant (free data). exp(-U)=psi1(u)^2+psi2(v)^2-1 in the interaction region of a collision; regular while >0.
Test 1: midpoint convexity of -log psi, -psi'/psi (both proved), arccos psi. Test 2: is {(h1,h2): psi1^2+psi2^2>1} convex? Pairs of data scaled to the boundary."""
import numpy as np
def sol(h):
    p,q=1.,0.;d=1/len(h)
    for x in np.abs(h):
        x=max(x,1e-9);t=np.arctan2(-q,x*p)          # p=r cos(t), focus inside the cell if t+x d>=pi/2
        if t+x*d>=np.pi/2: return 0.,-np.inf
        c,s=np.cos(x*d),np.sin(x*d);p,q=c*p+s*q/x,-x*s*p+c*q
    return p,q
g=np.random.default_rng(1);m=[9.,9.,9.];n=0;W=None
def rnd(k): return g.normal(size=k)*g.choice([.1,1,3],size=k)
while n<60000:
    k=g.choice([2,3,5,10]);A=rnd(k);B=rnd(k) if g.random()<.5 else A*g.uniform(.3,1)+g.normal(size=k)*.1;A,B=[x*g.uniform(.2,2) for x in (A,B)];a,b,c=sol(A),sol(B),sol((A+B)/2)
    if a[0]<=0 or b[0]<=0: continue
    assert c[0]>0;n+=1;z=[f(a)/2+f(b)/2-f(c) for f in (lambda y:-np.log(y[0]),lambda y:-y[1]/y[0],lambda y:np.arccos(min(1,y[0])))]
    if z[2]<m[2]: W=(A,B,a,b,c)
    m=[min(x,y) for x,y in zip(m,z)]
print('pairs',n,'min convexity defect: -log psi %.2e, -psi_v/psi %.2e, arccos psi %.3e'%tuple(m),W)
def E(X): return sol(X[0])[0]**2+sol(X[1])[0]**2-1 if min(sol(X[0])[0],sol(X[1])[0])>0 else -1.
def crit(X):
    lo,hi=0.,1.
    while E(hi*X)>0: hi*=2
    for _ in range(50):
        x=(lo+hi)/2
        if E(x*X)>0: lo=x
        else: hi=x
    return lo
best=9.
for i in range(20000):
    k=g.choice([2,3,5]);X=np.array([rnd(k),rnd(k)]);X*=crit(X);Y=np.array([rnd(k),rnd(k)]) if g.random()<.6 else X+g.normal(size=(2,k))*g.choice([.03,.3]);Y=Y*crit(Y);s=crit((X+Y)/2)
    if s<best: best=s;P=(X,Y)
print('smallest threshold factor of midpoints (convex set: >=1): %.6f'%best,P)
