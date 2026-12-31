"""Checks for CONE_GENERAL.md. Run: uv run --with numpy --with scipy --with mpmath python checks.py"""
import numpy as np
from scipy.special import gammaln, jv
from scipy.integrate import quad, solve_ivp

print("1. exponent conditions of Theorem 2: largest s, compared with min(1,k/(1-k))")
def ok(s,k,l=0.,n=1500):
    # l = rate of all losses; A = exponent of the size of the exterior data on the cone t = x D
    A=lambda x: np.maximum(-s+l*x,-k*x)
    for tau in np.linspace(0.01,1+s,n):
        x=np.linspace(0,tau,60)
        if tau*(1+k-2*l)<=1+2*s: continue                       # trapping
        if np.any(-1+(1+l)*x+A(x)>=0): continue                 # existence
        if np.any(-1+(1+2*l)*x+A(x)+np.maximum(A(x),-k*x)>=-s): continue   # error against shear
        return True
    return False
def smax(k,l=0.):
    lo,hi=0.,1.5
    for _ in range(14):
        m=(lo+hi)/2
        lo,hi=(m,hi) if ok(m,k,l) else (lo,m)
    return lo
for k in (.05,.1,.2,.386,.45,.6,.8):
    row=[smax(k,l) for l in (0,.01*k,.05*k,.2*k)]
    print(f"  k={k:5.3f} target={min(1,k/(1-k)):.3f} s(l=0,.01k,.05k,.2k)=",*(f"{r:.3f}" for r in row))
    assert abs(row[0]-min(1,k/(1-k)))<6e-3

print("2. one leg with bounded data: k/2 (relative sources) and k/(3+k) (sources of size 1)")
for k in (.1,.386,.7):
    def one(rel):
        best=0
        for s in np.linspace(0,1,2001):
            t=np.linspace(0,.9999,400)
            good=((1+k)*t>1+2*s)&(-1+(1-k)*t<-s)&((-1+t-2*s<-s) if rel else (-1+t<-s))
            # the inequalities are monotone in t, so the end point decides
            if good.any(): best=s
        return best
    print(f"  k={k}: {one(True):.4f} vs {k/2:.4f};  {one(False):.4f} vs {k/(3+k):.4f}")
    assert abs(one(True)-k/2)<2e-3 and abs(one(False)-k/(3+k))<2e-3

print("3. plane-symmetric cone: series against Bessel form, and growth exponent of the focusing")
from mpmath import mp, mpf, nsum, gamma as G, besselj, sqrt, inf
mp.dps=40
for s in (0,.3,.7):
    for z in (.5,5,40):
        ser=nsum(lambda n:(-mpf(z))**n*G(s+1)/(G(n+1)*G(n+s+1)),[0,inf])
        bes=G(s+1)*mpf(z)**(-mpf(s)/2)*besselj(s,2*sqrt(z))
        assert abs(ser-bes)<1e-12
print("  series = Gamma(s+1) z^(-s/2) J_s(2 sqrt z): ok")
def logfocus(s,k,m,D):
    # log of delta-integral of w^2 times e^t/omega at t = D/(1-k), v = delta x
    t=D/(1-k); T=(1-k+2*m)*t-D        # log(tau*delta)
    Z=np.exp(T)
    # int_0^1 x^{2s} g(Zx)^2 dx, g=Gamma(s+1)z^{-s/2}J_s(2sqrt z); x=y^2
    y=np.linspace(1e-9,1,400001); z=Z*y*y
    g=np.exp(gammaln(s+1))*z**(-s/2)*jv(s,2*np.sqrt(z))
    I=np.trapezoid(y**(4*s)*g*g*2*y,y)
    return -(1+2*s)*D+np.log(I)+(1+k)*t
for k,m in ((.3,0.),(.3,.2),(.2,.3),(.16,.4),(.0625,.25)):
    c=(k-m/2)/(1-k+m)
    out=[]
    for s in (max(c,0)+.15,max(c-.1,0)):
        h=(logfocus(s,k,m,6.)-logfocus(s,k,m,4.))/2
        pred=((1+k)-(2*s+1)*(1-k+m))/(1-k) if m>0 else ((1+k)/(1-k)-(1+2*s))
        out.append(f"s={s:.2f}: rate {h:+.3f} (formula {pred:+.3f})")
    print(f"  k={k} m={m} threshold {c:+.3f} | "+" | ".join(out))

print("4. vacuum self-similar cone, axisymmetric: div b = P(theta) - 2k, mean P = 2k")
def cone(P,eps=1.):
    th=np.linspace(0,np.pi,20001); p=P(th)
    mean=np.trapezoid(p*np.sin(th),th)/2; k=mean/2
    F=np.concatenate([[0],np.cumsum((p[1:]*np.sin(th[1:])+p[:-1]*np.sin(th[:-1]))/2*np.diff(th))])-2*k*(1-np.cos(th))
    b=np.where(np.sin(th)>1e-8,F/np.maximum(np.sin(th),1e-12),0)
    db=np.gradient(b,th); i=np.where((b[1:-2]<=0)&(b[2:-1]>0)&(th[1:-2]>.05)&(th[1:-2]<3.09))[0]+1
    return k,db[5]/k,[(th[j],(p[j]-2*k)/k) for j in i]
for name,P in (("sin^2",lambda t:np.sin(t)**2),("sin^4",lambda t:np.sin(t)**4),("sin^8",lambda t:np.sin(t)**8),
               ("plateau, cut-off 0.1",lambda t:np.clip((np.minimum(t,np.pi-t)-.1)/.1,0,1)**2)):
    k,pole,src=cone(P)
    print(f"  {name:22s} rate of b at the pole / k = {pole:+.3f}; expanding circles (theta, d/k):",[(round(a,3),round(d,3)) for a,d in src],
          " formal exponent/k (small k) =",[round(1-d/2,3) for _,d in src])
