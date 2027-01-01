# Checks for BLUESHIFT_BOUND.md. Run: ../.venv/bin/python check.py
import numpy as np, math
rng=np.random.default_rng(1)

# 1. weighted collar estimate: exponent of the homogeneous part, random histories b'=1-a
# claim: (1+s)(D(t')-D(t)) + (tau-db) - s*db <= -((1+s)c-1)*tau
worst=-9
for _ in range(400):
    n=600; dt=.05; a=np.repeat(rng.uniform(0,2.5,n//20),20)*rng.choice([.1,.4,1]); b=np.concatenate([[0],np.cumsum((1-a)*dt)]); t=np.arange(n+1)*dt
    s=rng.uniform(.1,3); c=rng.uniform(1/(1+s),1)
    G=c*t-b; D=G-np.minimum.accumulate(G)
    i=rng.integers(1,n+1); j=np.arange(i)
    tau=t[i]-t[j]; db=b[i]-b[j]
    worst=max(worst,((1+s)*(D[j]-D[i])+tau-db-s*db+((1+s)*c-1)*tau).max())
print("1. largest violation (must be <= 0 up to rounding):",worst); assert worst<1e-9

# 2. lower bound for sup a on an eternal solution with bounded w
def ok(A):   # True if contradiction (no solution) for this A
    k=1+np.logspace(-12,8,400001); d=k-1
    Y=np.log1p(1/d); kJ=k*(k*k*Y-k-.5)
    far=k>1e3; kJ[far]=1/3+1/(4*k[far])      # k^2 log(k/(k-1))-k-1/2 = 1/(3k)+1/(4k^2)+..
    return 3*A/(1-2*A)<1 and (kJ*(1-2*A)/(1+A)-A*Y).min()>math.log(1+A)
lo,hi=0,.2
for _ in range(40):
    m=(lo+hi)/2; lo,hi=(m,hi) if ok(m) else (lo,m)
print("2. A_* = %.4f, 2m/r = %.4f"%(lo,lo/(1+lo))); assert lo>.18

# 3. growing modes against amplified transversal orders (tables of OPEN_PROBLEM, INDEX_FORMULA; NUMERICAL inputs)
T=[("(1,1)",.386,1,2.674),("(2,2)",.661,3,2.877),("(3,3)",.768,5,3.092),("(4,4)",.8245,7,3.213),("(2,1)",.550,2,2.564),("(3,1)",.682,3,2.450),
("(4,1)",.758,4,2.370),("(3,2)",.730,4,2.558),("(5,1)",.805,5,2.316),("(6,1)",.838,6,2.275),("K=1/3",1/3,0,None),("K=.576",.576,1,1.064)]
print("3. name kappa e amplified N N-amplified leading_rate largest_transversal_rate")
for n,k,N,l in T:
    e=k/(1-k); q=math.ceil(e); assert N>=q-1; print("  %-7s %.3f %.3f %d %d %+d %s %.3f"%(n,k,e,q,N,N-q,l,k))

# 4. jump law on C: lowest jump J of d^j theta obeys J'=((j+1)a-j)J, so J=exp(gamma-j b) (gamma'=a, b'=1-a)
for j4 in range(4):
    t=np.linspace(0,9,90001); a=.6+.5*np.sin(1.7*t); I=lambda y:np.sum((y[1:]+y[:-1])/2*np.diff(t))
    assert abs(I((j4+1)*a-j4)-(I(a)-j4*I(1-a)))<1e-9
print("4. jump law exponent: ok")

# 5. long-period family: order e against half period, kappa=1-log(2+sqrt3)/H (leading order only)
l=math.log(2+3**.5)
print("5. e <= k iff H <= ",[round(l*(k+1),2) for k in range(1,6)]," leading-order e:",[(H,round(H/l-1,2)) for H in (1.723,3.848,5.663,7.506)])
