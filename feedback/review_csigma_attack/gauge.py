"""Estimate (2.6): distance of the data (h,k) to pure gauge, over the curvature norm, along the flow (Fourier mode).
If the constant C0 in (2.6) does not depend on T, the ratio stays constant. Run: ../.venv/bin/python gauge.py"""
import numpy as np
from modes import *
from scipy.integrate import solve_ivp
def gauge_cols(p,k,t):
    a,H=bg(p,t); g=1/a**2; out=[]
    for m in range(3):                                  # shift xi^m
        xi=np.eye(3)[m]/a[m]; xl=a**2*xi
        out.append((1j*(np.outer(k,xl)+np.outer(xl,k)),1j*np.outer(xi,k)*(H[:,None]-H[None,:])))
    out.append((2*np.diag(a*a*H)+0j,-np.outer(g*k,k)-np.diag(p/t**2)+0j))   # normal shift f
    return out
for name,p in [('Kasner u=1',kas(1)),('Kasner golden',kas((1+5**.5)/2)),('Kasner u=3',kas(3.))]:
    for d in [(0,0,1),(.02,.3,.95)]:
        for pol in (0,1):
            k=1000*np.array(d,float); ts=np.exp(-np.linspace(0,4,9)); sol=[]
            def f(t,y):
                h=y[:9].reshape(3,3); q=y[9:].reshape(3,3); a,H=bg(p,t)
                return np.r_[(2*a[:,None]**2*q+2*h*H[None,:]).ravel(),(-np.trace(q)*np.diag(H)-H.sum()*q-dR(k,a,h)).ravel()]
            h,q=start(p,k,pol); s=solve_ivp(f,(1,ts[-1]),np.r_[h.ravel(),q.ravel()],method='DOP853',t_eval=ts,rtol=1e-9,atol=1e-12)
            r0=[];r1=[];ce=0
            for t,y in zip(ts,s.y.T):
                h=y[:9].reshape(3,3); q=y[9:].reshape(3,3); a,H=bg(p,t); w=np.sqrt((k*k/a**2).sum())
                v=lambda h,q:np.r_[w*(h/np.outer(a,a)).ravel(),(a[:,None]*q/a[None,:]).ravel()]
                G=gauge_cols(p,k,t); ce=max([ce]+[np.abs(cons(k,a,H,*x)).max()/w/np.linalg.norm(v(*x)) for x in G])
                M=np.array([v(*x) for x in G]).T; M=M/np.linalg.norm(M,axis=0); b=v(h,q); E=np.linalg.norm(E_of(p,k,t,h,q))
                r0.append(w*np.linalg.norm(b)/E); r1.append(w*np.linalg.norm(b-M@np.linalg.lstsq(M,b,rcond=None)[0])/E)
            print('%-13s %-16s pol %d | synchronous gauge: %.3f -> %.3f | modulo gauge: min %.4f max %.4f | gauge data satisfy constraints to %.0e'%(name,d,pol,r0[0],r0[-1],min(r1),max(r1),ce))
