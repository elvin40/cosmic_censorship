"""Numbers for REVIEW_ENCLOSED.md: (1) wrinkled slice, (2) Kasner spheres, (3) size of the constants in Lemma C."""
import math
from scipy.optimize import brentq
VOL6=(4/3*math.pi*8)**(1/6)              # |B_2|^(1/6)
def nu(L):                               # L = log(1/s)
    return math.log(math.log(L)) if L>1 and math.log(L)>1 else 0.
print("(1) flat space, t=f(x), rapidity = zigzag of amplitude B along the slice, chart metric c*delta, x-extent 2")
print("    N >= max(1/c, ||k||_L6), k_xx=sqrt(c)B/2; best c gives N >= (VOL6*B/2)^(2/3)")
for e in (3,6,12,100,1000,10**6):
    L=e*math.log(10); B=L
    for _ in range(200):                 # s*4*sqrt(c)*sinh(B)/B = 2
        c=(VOL6*B/2)**(-2/3); B=math.log(2*B)+L-math.log(2*math.sqrt(c))
    N=(VOL6*B/2)**(2/3); print(f"    s=1e-{e}: B={B:.1f}  N>={N:.2f}  nu(s)={nu(L):.2f}"); assert N>nu(L)
def N(u,R,c,r0):                         # slice t=1, Omega = ball of radius r0 in B_2 = round sphere of radius R
    m=1/(1+u+u*u); Lc=R/r0; s=Lc/math.sqrt(c); th=(2/R-m)*s
    return max(1,c,1/c,Lc*Lc/s*VOL6,-1/th if th<0 else 1e9,1/(2-r0))
phi=(1+5**.5)/2
print("(2) Kasner, radius R x remaining time")
print(f"    u=phi R=11, chart c=1, r0=1: N={N(phi,11,1,1):.2f}")
for u,R0 in ((1,11),(phi,11),(1,None),(phi,None),(3,None),(10,None)):
    Rs=[R0] if R0 else [2*(1+u+u*u)*(1+j/40) for j in range(1,120)]
    b=min((N(u,r,c/20,r0/50),r,c/20,r0/50) for r in Rs for c in range(2,200) for r0 in range(20,99))
    print(f"    u={u:.3f}: N={b[0]:.2f} at R={b[1]:.2f} c={b[2]} r0={b[3]}; admissible iff logloglog(1/s)>{b[0]:.2f}")
assert N(phi,11,.2,1.42)<6.4
print("(3) need exp(exp(C l^p)) <= (1/s)^(1/20), l=logloglog(1/s), i.e. C l^p <= e^l-3: holds from l =")
for C,p in ((1,2),(1,4),(10,4)):
    f=lambda l:math.exp(l)-3-C*l**p
    l=60.
    while f(l-.01)>0 and l>.1: l-=.01
    print(f"    C={C} p={p}: {l:.2f}")
