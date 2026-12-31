# Checks for TOP_DOWN.md Section 7. E,B relative to T=d_t; e=|E|^2+|B|^2.
import numpy as np, sympy as sp
# 1. Linear Weyl fields: TT plane waves E=a(pol)f(k.x-wt), B=n x E. Weak limits as frequency N grows.
rng=np.random.default_rng(1)
def pol(n):
    a=np.cross(n,[.3,.5,.8]);a/=np.linalg.norm(a);b=np.cross(n,a)
    return np.outer(a,a)-np.outer(b,b),np.outer(a,b)+np.outer(b,a)
def curl_n(n,M): return np.array([np.cross(n,M[:,j]) for j in range(3)]).T
ns=rng.normal(size=(5,3));ns/=np.linalg.norm(ns,axis=1)[:,None]
c=rng.normal(size=(5,2));ph=rng.uniform(0,6.28,(5,2));w=rng.uniform(1,2,5)
X=rng.normal(size=(400000,4))   # gaussian weight = smooth test function phi
print("N   <e>   <E2-B2>   <E.B>   (Gaussian test function, Monte Carlo error ~ 1e-2)")
for N in (0.3,1,3,10,30):
    E=np.zeros((len(X),3,3));B=E.copy()
    for i,n in enumerate(ns):
        P=pol(n)
        for q in range(2):
            f=c[i,q]*np.cos(N*w[i]*(X[:,:3]@n-X[:,3])+ph[i,q])
            E+=f[:,None,None]*P[q];B+=f[:,None,None]*curl_n(n,P[q])
    e2=(E**2).sum((1,2));b2=(B**2).sum((1,2));eb=(E*B).sum((1,2))
    print(N,round((e2+b2).mean(),3),round((e2-b2).mean(),3),round(eb.mean(),3))
# 2. Kasner: critical spacetime curvature per unit log scale in the past of the vertex is constant.
t=sp.symbols('t',positive=True)
for p in [(-sp.Rational(1,3),sp.Rational(2,3),sp.Rational(2,3)),(sp.Rational(6,7),sp.Rational(3,7),-sp.Rational(2,7))]:
    e=sum((q*(1-q)/t**2)**2 for q in p)
    vol=sp.prod([t**q for q in p])*sp.prod([t**(1-q) for q in p]) # past cone volume ~ coordinate size t^(1-p) times density
    print("Kasner",p,"t*e*vol =",sp.simplify(t*e*vol))
# 3. Window length: y=log(s*Eh) falls at rate 1 without gain, so a window longer than log(K/c) needs gain.
