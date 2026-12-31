"""Analysis of a run: u*, past cone, cone averages, non-smooth coefficient of theta at the cone, exterior mu. Usage: cone_fit.py file.npz ..."""
import sys; sys.path[:0]=['../delay_direction','..']
from lib import *
G=.386145; EPS=G/(1-G); W1=2*np.pi/((1-G)*3.445452402)
def cone(o,U,R,H):
    S=[(u,r,h) for u,r,h in zip(U,R,H)]; e,us=ustar(S); d=np.diff(e); q=d[1:]/d[:-1]; good=np.where(abs(-2*np.log(np.abs(q))-3.4453)<.06)[0]; k=good[-1]+1 if len(good) else len(q)-1; k=min(k,len(e)-2); rho=np.exp(-HE); u0=e[k+1]+(e[k+1]-e[k])*rho/(1-rho)
    T=-np.log(np.maximum(u0-U,1e-300)); j1=np.searchsorted(U,e[k+1]); gb=[o.C@o.geo(h)[2] for h in H[:j1+1]]; cv=lambda i,r:np.cos(np.arccos(np.clip(2*min(r/R[i],1)-1,-1,1))*np.arange(o.N))@gb[i]
    r=1.42*np.exp(-T[j1]); L=np.zeros(j1+1); L[j1]=r
    for i in range(j1,0,-1): du=U[i]-U[i-1]; kk=cv(i,r)/2; r=r+du/2*(kk+cv(i-1,min(r+du*kk,R[i-1]))/2); L[i-1]=r
    return u0,T[:j1+1],L,e,k
def fitc(o,h,R,rc,deg,win=.35,add=0.,osc=True):          # theta(y), y=log(r/rc), least squares with polynomial + |y|^eps on each side (threshold: first odd harmonics)
    y=win*np.cos(np.pi*(np.arange(240)+.5)/240); x=rc*np.exp(y)/R; y=y[x<=1]; x=x[x<=1]; th=o.ev(o.x*(o.B@h),x)
    ps=[]
    for s in (1,-1):
        m=(y*s>0); p=np.where(m,abs(y)**EPS,0); lg=W1*np.log(np.abs(y)); ps+=[p*np.cos(lg),p*np.sin(lg)] if osc else [p]
    th=th+add*ps[0]; A=np.column_stack([np.polynomial.chebyshev.chebvander(y/win,deg)]+ps); c,_,_,_=np.linalg.lstsq(A,th,rcond=None); res=abs(A@c-th).max(); n=2 if osc else 1
    return np.hypot.reduce(c[deg+1:deg+1+n]),np.hypot.reduce(c[deg+1+n:]),res,abs(th).max()
if __name__=='__main__':
    for f in sys.argv[1:]:
        z=np.load(f); U,R,H=z['u'],z['R'],z['H']; o=Ops(H.shape[1]); u0,T,rc,e,k=cone(o,U,R,H); mu=[];the=[];ext=[];inn=[]; xf=np.linspace(0,1,1500)
        for i in range(len(T)):
            b,g,gb=o.geo(H[i]); m=o.ev(1-gb/g,xf); xc=min(rc[i]/R[i],1); mu.append(o.ev(1-gb/g,[xc])[0]); the.append(o.ev(o.x*b,[xc])[0]); ext.append(m[xf>=xc].max() if xc<1 else mu[-1]); inn.append(m[xf<=xc].max())
        mu,the,ext,inn=map(np.array,(mu,the,ext,inn)); t=-np.log(rc); a=mu/(1-mu)
        print(f,'u*',u0,'echo half periods',np.round(-np.log(np.diff(e)[1:]/np.diff(e)[:-1])[:k+1],4),'R/rc %.2f..%.2f'%((R[:len(T)]/rc).min(),(R[:len(T)]/rc).max()))
        for t1 in np.arange(t[-1]-1.0-3*HE,t[-1]-1.0,HE)[:3]:
            w=(t>=t1)&(t<=t1+HE); av=lambda q:np.trapezoid(q[w],t[w])/np.ptp(t[w]); print('   t0 %.2f <a> %.4f <a theta0> %.4f mu(C) %.3f..%.3f theta0 %.3f..%.3f | max mu inside %.4f outside %.4f'%(t1,av(a),av(a*the),mu[w].min(),mu[w].max(),the[w].min(),the[w].max(),inn[w].max(),ext[w].max()))
        for Tq in (T[-1]-2.6,T[-1]-1.9,T[-1]-1.3):
            i=int(np.argmin(abs(T-Tq))); print('   T %.2f coefficient (out,in), residual, max|theta|:'%T[i],' | '.join('deg %d: %.1e %.1e %.0e %.2f'%((d,)+fitc(o,H[i],R[i],rc[i],d)) for d in (8,12,16)),'| control, add 1e-3 outside: %.3e %.1e'%fitc(o,H[i],R[i],rc[i],12,add=1e-3)[:2],flush=True)
