"""Checks for ONE_EXIT.md. Run: ../.venv/bin/python checks.py"""
import sympy as sp, math
from fractions import Fraction as F

# 1. Twist-potential equation on Kasner for X = d_1 (independent of x1):
#    (1/t) d_t( t^(1-4p1) w_t ) = t^(-4p1) sum_{i=2,3} t^(-2p_i) d_i^2 w.
#    Polynomial data q(x2,x3) give a finite series w = sum_k L^k-type terms, smooth for t>0.
t,y,z=sp.symbols('t y z',positive=True)
def ladder(p,q,nmax=6):
    p1,p2,p3=p
    w=t**(4*p1)*q; tot=w                      # leading term: w_t t^(1-4p1) = const*q
    for _ in range(nmax):
        src=t**(1-4*p1)*(t**(-2*p2)*sp.diff(w,y,2)+t**(-2*p3)*sp.diff(w,z,2))
        if sp.simplify(src)==0: break
        w=sp.integrate(sp.expand(sp.integrate(sp.expand(src),t)*t**(4*p1-1)),t); tot+=w
    res=sp.diff(t**(1-4*p1)*sp.diff(tot,t),t)-t**(1-4*p1)*(t**(-2*p2)*sp.diff(tot,y,2)+t**(-2*p3)*sp.diff(tot,z,2))
    return sp.simplify(sp.expand(res))
def kas(u):
    D=1+u+u*u; return (-u/D,(1+u)/D,u*(1+u)/D)
for u in (sp.Integer(1),sp.Rational(3,2),sp.Integer(2),sp.Integer(3)):
    for q in (sp.Integer(1),y,z,z**2,z**3,y*z,y**2):
        assert ladder(kas(u),q)==0,(u,q)
print("1. twist modes with polynomial data solve the equation: ok")

# 2. N(u) = number of (a,b,c) with 2|p1| - a c1 - b c2 - c c3 > 0, against m = 3.
def count(u):
    D=1+u+u*u; c1,c2,c3=(1+u)**2/D,u*u/D,1/D; lam=2*u/D; L=[]
    for a in range(3):
        for b in range(8):
            for c in range(400):
                r=lam-a*c1-b*c2-c*c3
                if r>0: L.append(((a,b,c),r))
    return L,c1+c2+c3
print("2.  u    N  m  sum(rates) sum(weights)")
for u in (F(1),F(1001,1000),F(11,10),F(3,2),F(1618,1000),F(2),F(5,2),F(3),F(10)):
    L,S=count(u); print("  %7.4f %3d  3  %.4f  %.4f"%(u,len(L),float(sum(r for _,r in L)),float(S)), [m for m,_ in L][:6])
    assert S==2 and all(m[0]==0 for m,_ in L) and (len(L)==3 if u==1 else len(L)>=4)

# 3. Gowdy: Kasner exponents at velocity v; twist rate minus weight of d_theta changes sign at v=2.
v=sp.symbols('v',positive=True); d=v**2+3
P=[(v**2-1)/d,2*(1-v)/d,2*(1+v)/d]
assert sp.simplify(sum(P)-1)==0 and sp.simplify(sum(x**2 for x in P)-1)==0
print("3. lambda =",sp.factor(-2*P[1]),"  lambda-c_theta =",sp.factor(-2*P[1]-(1-P[0])))

# 4. Model: end at position q on a line, n(x)=a+s*x (amplitude at stage 0). At stage j the rescaled
#    amplitude at q is e^{lam j} n(q); gradient part s e^{(lam-c) j}. A good end exists iff n(q)=0, i.e. q=-a/s.
#    With N=2 amplitudes and one position no good end for generic a.
import random
lam,c=2/3,4/3; random.seed(1)
def stays(n,grad,q,J=40,d=.3): return all(math.exp(lam*j)*max(map(abs,n(q)))<d and all(abs(g)*math.exp((lam-c)*j)<d for g in grad) for j in range(J))
ok1=ok2=0
for _ in range(200):
    a,b=random.uniform(-.01,.01),random.uniform(-.01,.01)
    ok1+=stays(lambda q:(a+.1*q,),(.1,),-a/.1)
    ok2+=any(stays(lambda q:(a+.1*q,b+.05*q),(.1,.05),q) for q in (-a/.1,-b/.05,0))
print("4. model, 200 random perturbations: N=1,m=1 good ends:",ok1,"; N=2,m=1:",ok2)
assert ok1>=195 and ok2<=2
