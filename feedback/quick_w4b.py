import sys,numpy as np
sys.path.insert(0,'review_scan')
from dn import run,grid
from quick_w4 import W24
from scipy.optimize import minimize
# 1. validation against evolution
N=1601;v=grid(1.,N)
for name,f in (('gauss',lambda x:np.exp(-((x-.5)/.15)**2)),('two opp',lambda x:np.exp(-((x-.3)/.1)**2)-.7*np.exp(-((x-.7)/.08)**2)),('x^2',lambda x:x*x)):
    W2,W4=W24(f(np.linspace(0,1,801)))
    out=[]
    for s in (.2,.4,.6):
        K=run(v,s*f(v))[2][-1];W=1-np.exp(-K);out.append('s=%.1f: W/s^2 %.5f, (W-s^2W2)/s^4 %.5f'%(s,W/s**2,(W-s*s*W2)/s**4))
    print(name,'formula W2 %.5f W4 %.5f |'%(W2,W4),' ; '.join(out),flush=True)
# 2. adversarial search: minimize W4/W2^2 (scale invariant) over a basis
n=301;x=np.linspace(0,1,n);rng=np.random.default_rng(0)
def basis(kind,m):
    if kind=='fourier': return np.array([np.cos(np.pi*k*x) for k in range(1,m+1)]+[np.sin(np.pi*k*x) for k in range(1,m+1)])
    if kind=='bumps': c=np.linspace(.05,.95,m);return np.array([np.exp(-((x-ci)/(.7/m))**2) for ci in c])
    if kind=='poly': return np.array([x**k for k in range(1,m+1)])
    if kind=='steps': c=np.linspace(.05,.95,m);return np.array([np.tanh(60*(x-ci)) for ci in c])
best=[]
for kind,m in (('fourier',6),('bumps',10),('poly',8),('steps',10)):
    B=basis(kind,m)
    def obj(c):
        W2,W4=W24(c@B);return W4/max(W2,1e-300)**2
    lo=1e9;arg=None
    for t in range(12):
        c0=rng.standard_normal(len(B))
        r=minimize(obj,c0,method='Nelder-Mead',options={'maxiter':1500,'xatol':1e-4,'fatol':1e-6})
        if r.fun<lo: lo=r.fun;arg=r.x
    h=arg@B;chk=[W24(np.interp(np.linspace(0,1,nn),x,h)) for nn in (301,601)]
    print(kind,m,'min W4/W2^2 = %.4f'%lo,'| recheck at 301,601 pts:',['%.4f'%(b/a**2) for a,b in chk],flush=True)
