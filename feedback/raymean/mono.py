"""Nondecreasing data: is the pointwise excess D or the partial mean M of (G) nonnegative on the ray? (R=1)"""
from parts2 import *
F={'v':lambda v:v,'v^4':lambda v:v**4,'step .2 w.05':lambda v:np.tanh((v-.2)/.05),'step .5 w.05':lambda v:np.tanh((v-.5)/.05),'step .8 w.05':lambda v:np.tanh((v-.8)/.05),'sqrt':lambda v:np.sqrt(v+.01),'log1':lambda v:-np.log(1.03-v)}
for nm,f0 in F.items():
    v=np.linspace(0,1,401);f=lambda v:f0(v)-f0(np.zeros(1));s=thr(v,f(v))
    for x in (.1,.9,.99):
        for N in (401,801):
            q=go(N,1.,lambda v:x*s*f(v));print('%-13s %.2f %d K %.3e gap %.3e part1 %.3e part2 %.3e | min M %.2e (y=%.2f) | min D %.2e (y=%.2f)'%(nm,x,N,*q[:4],*q[6:]),flush=True)
