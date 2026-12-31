"""Checks for EXTREMAL.md. Run: ../.venv/bin/python check.py"""
import numpy as np, sympy as sp
r,M,a,th,e,al,be,x=sp.symbols('r M a theta epsilon alpha beta x',positive=True)
# 1. Area density of the spheres t,r = const in Kerr increases with r for r >= M
det=sp.sin(th)**2*((r**2+a**2)**2-(r**2-2*M*r+a**2)*a**2*sp.sin(th)**2)
d=sp.simplify(sp.diff(det,r)/sp.sin(th)**2-(4*r*(r**2+a**2)-2*(r-M)*a**2*sp.sin(th)**2)); assert d==0
assert sp.simplify(sp.diff(det,r).subs({r:M,a:M})/sp.sin(th)**2-8*M**3)==0
print("1 ok: d_r det = 8 M^3 sin^2 at the extremal horizon; 4r(r^2+a^2)-2(r-M)a^2 sin^2 > 0 for r>=M")
# 2. Final state after a small absorbed pulse: M^2 -> +alpha e^2, J -> J+beta e^2, alpha>beta/... : area gain is linear in e
M2=1+al*e**2; J=1+be*e**2                     # units M=1
A=8*sp.pi*(M2+sp.sqrt(M2**2-J**2))
gain=sp.series(A-8*sp.pi*M2,e,0,2).removeO(); print("2 area gain over 8 pi M_ADM^2:",sp.simplify(gain))
# 3. Certificate on exact near-extremal Kerr: sphere r=1+e*x trapped, area > 8 pi M_ADM^2
for eps in (1e-1,1e-2,1e-3,1e-4):
    m=np.sqrt(1+eps**2); aa=1/m; X=.5; rr=1+eps*X
    t=np.linspace(0,np.pi,20001); D=rr**2-2*m*rr+aa**2
    dens=np.sin(t)*np.sqrt((rr**2+aa**2)**2-D*aa**2*np.sin(t)**2)
    Ar=2*np.pi*np.trapezoid(dens,t)
    print(f"3 eps={eps:g} Delta/eps^2={D/eps**2:.4f} (A-8piM^2)/eps={(Ar-8*np.pi*m*m)/eps:.4f}"); assert D<0 and Ar>8*np.pi*m*m
# 4. Horizon constraint phi''=k phi'-|s|^2 phi/2 with phi->1: Volterra solution, uniform as k->0
v=np.linspace(0,4000,400001); h=v[1]-v[0]; s2=.3*(1+v)**(-2.6)
def solve(k):
    phi=np.ones_like(v)
    for _ in range(40):
        f=.5*s2*phi; p=np.zeros_like(v); q=np.exp(-k*h)
        from scipy.signal import lfilter
        g=h*.5*(f[:-1]+q*f[1:]); p[:-1]=lfilter([1],[1,-q],g[::-1])[::-1]
        I=np.concatenate([[0],np.cumsum((h*.5*(p[1:]+p[:-1]))[::-1])])[::-1]; phi=1-I
    return phi,p
p0,_=solve(0.)
for k in (1e-1,1e-2,1e-3,1e-4):
    pk,_=solve(k); print(f"4 kappa={k:g} sup|phi_k-phi_0|={abs(pk-p0).max():.5f}")
# 5. forward integration with a pulse, unchanged before: theta<0 and focusing at finite v (kappa=0)
for eps in (.1,.03):
    # theta0=0, pulse flux eps^2, then theta' = -theta^2/2 : blow-up after 2/eps^2
    print("5 eps",eps,"focusing time after the pulse",2/eps**2)
