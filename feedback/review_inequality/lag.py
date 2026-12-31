"""Independent solver: Lagrangian in the ingoing rays (no grid derivative, no interpolation). Nothing is taken from sim.py.
Node i: d xi/dt = -(1-rho), dh/dt = p theta. Conservative sums that are exact for constant integrands. Complex step for the linear flow."""
import numpy as np
EPS=1e-30
def geo(xi,h):
    h0=h[0]-xi[0]*(h[1]-h[0])/(xi[1]-xi[0])
    X=np.concatenate([[0],xi]); H=np.concatenate([[h0],h]); x=-np.expm1(-X); e=np.exp(-X); dX=np.diff(X); dH=np.diff(H)
    dx=e[:-1]*-np.expm1(-dX); av=lambda f:.5*(f[1:]+f[:-1]); cum=lambda c:np.concatenate([[0],np.cumsum(c)])
    dv=lambda f:np.concatenate([[0],f[1:]/x[1:]])
    th=dv(cum(av(x)*dH)); g=np.exp(cum(av(dv(th*th))*dx)); s=dv(cum(av(g*th*th)*dx)); m=s/(g-s)
    mx=dv(m); G=np.concatenate([np.cumsum((av(mx)*dx)[::-1])[::-1],[0]]); gam=np.exp(-G)
    rho=np.where(e.real>0,-np.expm1(-G)/e,0); rho[-1]=mx[-1]; p=gam*mx
    return dict(X=X,H=H,th=th,m=m,rho=rho,p=p,a=m[-1],E=2*np.sum(dH*dH/dX),w=dH/dX,x=x,gam=gam)
def Q(xi,h): return geo(xi,h)['a']
def run(xi,h,T,dt=.04,rec=25):
    n=int(np.ceil(T/dt)); dt=T/n; A=0j; out=[]; xi=xi.astype(complex); h=h.astype(complex)
    f=lambda X,H:(lambda q:(-(1-q['rho'][1:]),(q['p']*q['th'])[1:],q['a']))(geo(X,H))
    for i in range(n+1):
        if i%rec==0 or i==n: q=geo(xi,h); out.append((i*dt,A,q['a'],q['E'],np.abs(q['w'].real).max()))
        if i==n: break
        k=xi.real>1.3*dt; xi,h=xi[k],h[k]
        a=f(xi,h); b=f(xi+dt/2*a[0],h+dt/2*a[1]); c=f(xi+dt/2*b[0],h+dt/2*b[1]); d=f(xi+dt*c[0],h+dt*c[1])
        xi,h,A=(y+dt/6*(a[j]+2*b[j]+2*c[j]+d[j]) for j,y in enumerate((xi,h,A)))
    return np.array(out),xi,h
def tune(xi,h,T,lo=.9,hi=1.4,dt=.04,target=1.,nb=18):
    """amplitude with E(T)=target: bisection (failure or E>target = collapse side), then Newton"""
    def ev(al):
        try:
            with np.errstate(all='ignore'): o,_,_=run(xi,(al+1j*EPS)*h,T,dt,rec=10**9)
            return o[-1,3] if np.isfinite(o[-1,3]) else None
        except IndexError: return None
    for _ in range(nb):
        al=(lo+hi)/2; E=ev(al)
        if E is None or E.real>target: hi=al
        else: lo=al
        if E is not None and abs(E.real-target)<.1: break
    for _ in range(6):
        E=ev(al); s=(E.real-target)/(E.imag/EPS); al-=s
        if abs(s)<1e-12: break
    return al
