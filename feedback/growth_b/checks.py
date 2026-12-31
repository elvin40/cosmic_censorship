# Checks for GROWTH_B.md. Run: ../.venv/bin/python checks.py  (uses ../exit_echo/ss_spectrum.py)
import sys, os, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "exit_echo"))
import numpy as np, sympy as sp
import ss_spectrum as S
# 1. smooth curvature modes of the collapsing stiff universe: R''+R'/eta = R_rr+2R_r/r
e,r=sp.symbols('e r'); y=-e   # y=-eta>0
L=lambda R: sp.simplify(sp.diff(R,e,2)+sp.diff(R,e)/e-sp.diff(R,r,2)-2*sp.diff(R,r)/r)
for n in range(4):
    c=sp.symbols(f'c0:{n+1}'); d=sp.symbols(f'd0:{n+1}')
    P=sum(c[i]*r**(2*i)*y**(2*(n-i)) for i in range(n+1))
    sol=sp.solve(sp.Poly(sp.expand(L(P)),e,r).coeffs() if n else [],c[1:],dict=True) if n else [{}]
    P=P.subs(sol[0]).subs(c[0],1)
    Q=sum(d[i]*r**(2*i)*y**(2*(n-i)) for i in range(n+1))
    G=sp.expand(sp.simplify(L(P*sp.log(y)+Q)*e**2))
    q=sp.solve(sp.Poly(G,e,r).coeffs(),d,dict=True) if sp.simplify(G)!=0 else [{}]
    G2=sp.simplify(L((P*sp.log(y)+Q).subs(q[0])))
    print(f"n={n} rate={sp.Rational(-4*n,3)} P={sp.factor(P)} L(P)={L(P)} L(P log y+Q)={G2} Laplacian(P)={sp.simplify(sp.diff(P,r,2)+2*sp.diff(P,r)/r)}")
    assert L(P)==0 and G2==0
# 2. mass ratio of this background on the past cone of O: a=(-eta)^(1/2), mu=H^2 r_areal^2 at r=-eta
a=sp.sqrt(y); H=sp.diff(a,e)/a**2
mu=sp.simplify(H**2*(a*y)**2); print("mu_C =",mu," a_C =",mu/(1-mu)); assert mu==sp.Rational(1,4)
# 3. static scale-invariant (Wyman) state a=1, theta=1, zeta=-1, W=1 solves LIMITS.md (2.1)-(2.3)
A,t,z,W=1,1,-1,1
print("Wyman residuals:",W*(A*t+z),W*(A-1),(1+A)*(t*t-A),-A*z-t,A*t+z,(1+A)*(A-z*z))
# 4. linearized flow at k^2=1/3, Chebyshev, against 1, 0, -4/3 (double), -8/3
for N in (44,52,60,68,76):
    H_,k,o,it,res=S.solve(3**-.5,N)
    ev=np.linalg.eigvals(S.jac(H_,o)); ev=ev[np.argsort(-ev.real)]
    print(f"N={N} k2={k*k:.8f} res={res:.0e} top",np.round(ev[:6],3), "mean of 3rd,4th:",np.round(ev[2:4].mean().real,5),flush=True)
# 5. h_top < lambda is sharp: solenoid (2x mod 1, y/4+cos/2): entropy = log 2 = unstable rate, open basin.
rng=np.random.default_rng(0); x=rng.random(20000); y=rng.uniform(-1,1,(20000,2)); r0=rng.random(20000)
def f(x,y): return (2*x)%1, y/4+.5*np.c_[np.cos(2*np.pi*x),np.sin(2*np.pi*x)]
ok=True
for _ in range(30): x,y=f(x,y); ok&=bool((np.hypot(*y.T)<=.75+1e-9).all()) if _ else True
print("solenoid: all 20000 random starts enter and stay in the trapping region:",ok)
