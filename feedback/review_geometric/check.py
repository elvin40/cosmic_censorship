import numpy as np
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
# ---------- 1. Kasner (-1/3,2/3,2/3), past cone of O. Momentum (cos a, sin a).
gx,gw=leggauss(400)
def I(fun,t):                       # int_0^t fun(s) ds with s=e^y (algebraic endpoint behaviour)
    lo,hi=np.log(t)-60,np.log(t); n=12; e=np.linspace(lo,hi,n+1); tot=0
    for l,h in zip(e[:-1],e[1:]):
        y=(h-l)/2*gx+(h+l)/2; s=np.exp(y); tot+=np.sum(gw*(h-l)/2*fun(s)*s)
    return tot
def K(a,t):
    c,s_=np.cos(a),np.sin(a)
    E=lambda s:np.sqrt(c*c*s**(2/3)+s_*s_*s**(-4/3))
    x1=I(lambda s:c*s**(2/3)/E(s),t); rho=I(lambda s:s_*s**(-4/3)/E(s),t)
    # d/da of c_i s^{-2p_i}/E ; determinant form (c c'+..)=1/E^3 * s^{-2/3}
    dx1=I(lambda s:-s_*s**(-2/3)/E(s)**3,t); drho=I(lambda s:c*s**(-2/3)/E(s)**3,t)
    aff=I(lambda s:1/E(s),t)
    mer=np.sqrt(t**(-2/3)*dx1**2+t**(4/3)*drho**2); circ=t**(2/3)*rho
    r=np.sqrt(mer*circ/np.sin(a))
    return r,aff,E(t),mer,circ
def B(a,t,h=1e-4):                  # log dr/ds = log( dr/dt * E )
    rp=(K(a,t*(1+h))[0]-K(a,t*(1-h))[0])/(2*t*h); return np.log(rp*K(a,t)[2])
print("1. Kasner: angle, dB/dlog(1/tau), dB/dlog(1/s), dlog r/dlog tau, dlog s/dlog tau (late), B(1)")
for a in (1e-3,.3,.8,np.pi/2):
    t1,t2=1e-6,1e-8
    k1,k2=K(a,t1),K(a,t2); L=np.log(t1/t2)
    print("  %.3f  %.5f  %.5f  %.5f  %.5f   %.4f"%(a,(B(a,t2)-B(a,t1))/L,(B(a,t2)-B(a,t1))/np.log(k1[1]/k2[1]),np.log(k1[0]/k2[0])/L,np.log(k1[1]/k2[1])/L,B(a,1.)))
print("   pole a=1e-9:",(B(1e-9,1e-3)-B(1e-9,1.))/np.log(1e3))
ag,aw=leggauss(80); a=(ag+1)*np.pi/2; aw=aw*np.pi/2
h=1e-4; A=0;m=0;neg=0;I2=0;curl=0
for ai,w in zip(a,aw):
    k0=K(ai,1.);kp=K(ai,1+h);km=K(ai,1-h)
    dlog=lambda j:(np.log(kp[j])-np.log(km[j]))/(2*h)
    E1=k0[2]; # L_T: dt=1; expansion theta = 2 dlog r/dt along the generator
    th=2*(np.log(kp[0])-np.log(km[0]))/(2*h); s2=.5*(dlog(3)-dlog(4))**2
    p=-np.cos(ai)**2/3+2/3*np.sin(ai)**2; H=th-(1-p); ub=H-(1-p)
    dA=2*np.pi*k0[0]**2*np.sin(ai)*w; A+=dA; m+=th*ub*dA; neg+=dA*(ub<0)
    if abs(ai-a[40])<1e-12: print("   near equator: theta=%.5f sigma2=%.5f sigma2/theta=%.5f other exp=%.4f"%(th,s2,s2/th,ub))
    if ai==a.min(): print("   near pole: theta=%.4f other=%.4f"%(th,ub))
print("   A/4pi=%.4f  2m/r=%.4f  fraction other<0 =%.3f"%(A/4/np.pi,1-m/16/np.pi,neg/A))
print("   equator: a = kappa+theta/2-2 =",5/3+3/2-2,"; -div b=1, sigma2/theta=",.5/3,"; h_local<",(7/6)/(1/3),"; h_total<",(5/3-1)/(1/3))
# ---------- 2. Schwarzschild M=1, past cone (interior) of a point of r=0; generator (E,Lz=1)
print("2. Schwarzschild: E, dB/dlog(1/r)*(2/3) = rate per log(1/tau), between r=1e-4,1e-6; monotone on (1e-6,1.5)")
def S(E,r):
    q=lambda x:np.sqrt(E*E+(2/x-1)/x**2)
    f=lambda x:2/x-1
    phi=I(lambda x:1/x**2/q(x),r); aff=I(lambda x:1/q(x),r)
    # d/dE at fixed r of phi and t
    pE=I(lambda x:-E/x**2/q(x)**3,r); tE=I(lambda x:(f(x)/x**2)/q(x)**3/f(x),r)
    J=np.sqrt(f(r)*tE**2+r*r*pE**2)*r*np.sin(phi)
    return np.sqrt(J),aff,q(r)
def BS(E,r,h=1e-4): return np.log((S(E,r*(1+h))[0]-S(E,r*(1-h))[0])/(2*r*h)*S(E,r)[2])
for E in (0,.5,3.):
    rs=np.geomspace(1e-6,1.5,25); b=[BS(E,r) for r in rs]
    print("  ",E,round((BS(E,1e-6)-BS(E,1e-4))/np.log(100)*2/3,5),bool(np.all(np.diff(b)<1e-6)))
# ---------- 3. Minkowski, K = scaling + boost(beta): rate a at the attracting generator
import sympy as sp
be,z=sp.symbols('beta z',positive=True)  # round section, z=cos; K r = r(1+be z) on generators => label flow b
divb=sp.simplify(-2*be*z)               # gradient conformal field b=be*grad(z): div b = be*Lap z = -2 be z
th=2-divb; bz=be*(1-z**2)               # b.grad f = be(1-z^2) f'
kap=sp.simplify(th/2-bz*sp.diff(sp.log(th),z)); a_=sp.simplify((kap+th/2-2).subs(z,1))
print("3. Minkowski scaling+boost, attracting generator: theta,kappa,a =",th.subs(z,1),sp.simplify(kap.subs(z,1)),a_,"; (3.4): h <",sp.simplify(a_/(2-kap.subs(z,1))))
# ---------- 4. Clifford algebra of Theorem A step 4. T^2=+1, e_i^2=-1
s0=np.eye(2);sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]).astype(complex)
T=np.kron(sx,s0); e=[1j*np.kron(sy,s) @ np.eye(4) for s in (sx,sy,sz)]
nu=e[2]; eps=T@nu; ac=lambda x,y:x@y+y@x; Z=lambda x:np.allclose(x,0)
assert all(Z(ac(T,x)) for x in e) and all(np.allclose(ac(e[i],e[j]),-2*(i==j)*np.eye(4)) for i in range(3) for j in range(3))
assert np.allclose(T,T.conj().T) and np.allclose(nu,-nu.conj().T)
assert np.allclose(eps@eps,np.eye(4)) and np.allclose(eps,eps.conj().T) and Z(ac(eps,nu)) and all(Z(eps@x-x@eps) for x in e[:2])
assert all(Z(ac(eps,nu@x)) for x in e[:2])       # nu e_A odd
hn,ht=1.7,.6; M=-.5*nu@(hn*(-1)*nu*(-1)+ht*T)     # sum e_A e_B II_AB/2 = -H/2; H=hn nu+ht T
ev=np.linalg.eigvalsh(M); print("4. even part eigenvalues",ev,"= +-(hn+-ht)/2 with one common sign"); assert Z(M@eps-eps@M)
rng=np.random.default_rng(0); q=rng.normal(size=(2,2)); q=q+q.T   # trace-free II drops out
assert Z(sum((q-np.trace(q)/2*np.eye(2))[i,j]*e[i]@e[j] for i in range(2) for j in range(2)))
# R(X,Y)phi=0 for all phi, X,Y spatial => R_{ij ab}=0: the 6 bivectors are independent
bv=[T@x for x in e]+[e[0]@e[1],e[0]@e[2],e[1]@e[2]]; print("   rank of bivectors:",np.linalg.matrix_rank(np.array([np.concatenate([x.real.ravel(),x.imag.ravel()]) for x in bv])))
# ---------- 5. scalar field count
k=sp.symbols('k',positive=True); print("5. scalar: h <",sp.simplify(((1+k**2)+1-2)/(2-(1+k**2))))
