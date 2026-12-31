import sys,time; sys.path.insert(0,'../smooth_naked'); import numpy as np
from core import *; import ext as X
print('A. threshold table, own Taylor march and own ray code')
for n in (48,96):
    c=series(X.choptuik(n),P0); r=march(c,full=True); y=r[3].y[:,-1].reshape(4,n); print(n,'<a>',c['ab'],'max|th0|',abs(c['th']).max(),r[:3],'<a>_FC',np.expm1(y[0]).mean(),'s0',pick(c),flush=True)
for kw in ({},dict(dt=.005,gap=.015)): t=time.time(); print(rays(c,**kw),time.time()-t)
print('B. constant data, smooth: author / march / rays')
for K in (.05,.1,.2,.3,.34,.4,.45,.55,.6,.7,.8,.9):
    c=series(-K**.5*np.ones(8),P0); print(K,X.ext(X.Cone(-K**.5*np.ones(8),P0))[:2],march(c)[:2],rays(c)[:3],'q0 %.3f'%c['q'][0],flush=True)
print('C. constant data, rough: own planar ODE against author window')
def ode(K,C,smax=60,s0=1e-7):
    k=K**.5;e=K/(1-K); th=1/k-C/k*s0**e          # x = s0 to leading order
    def g(l,y):
        s=np.exp(l);lk,z,t,D=y;a=np.expm1(lk);w=1-D; return s*np.array([t*t-a,-a*z-t,w*(a*t+z)/D,-(a-1)*w])
    ev=lambda l,y:y[0]-np.log(1e4); ev.terminal=True
    r=solve_ivp(g,[np.log(s0),np.log(smax)],[np.log(1/(1-K0(K))),-k,th,(1-aa(K))*s0],method='LSODA',rtol=1e-10,atol=1e-14,events=ev)
    return ('trapped' if len(r.t_events[0]) else 'naked'),np.sign(r.y[2,-1])
aa=lambda K:K; K0=lambda K:K/(1+K)                # a=<zeta^2>=K on C, mu=a/(1+a)
for K in (.1,.2,.3,.32,.33,.34,.4):
    def edge(a,b,sg):
        for _ in range(34):
            m=(a+b)/2; r=ode(K,m); a,b=(m,b) if r[0]=='trapped' and r[1]==sg else (a,m)
        return b
    lo,hi=edge(0,6,1),edge(6,0,-1); print(K,'%.5f %.5f %.2e'%(lo,hi,hi-lo),flush=True)
print('D. author phase points, A,k: naked .2126 / not .213; .5,.40 undecided by march')
for A,k in ((.4,.2126),(.4,.2134),(.5,.29),(.5,.40),(.5,.45)):
    t=np.arange(96)*P0/96; c=series(-k+A*2**.5*np.cos(2*np.pi*t/P0),P0); print(A,k,march(c)[:3],rays(c),rays(c,dt=.005,gap=.015),flush=True)
