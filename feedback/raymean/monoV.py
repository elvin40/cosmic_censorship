"""Is V*e^K*(kap/2-K-T) = int_0^V D e^A dr nondecreasing in V? (stronger, local in V)"""
import sys;sys.path[:0]=['../order2','../order_proof','../review_scan','../refcode']
from core import *;import red
for nm,f0 in red.FAM.items():
    v=np.linspace(0,3,401);s=thr(v,f0(v))
    for x in (.1,.9):
        for N in (401,801):
            v=np.linspace(0,3,N);R=run(v,x*s*f0(v))[1];W=v*np.exp(R[0])*(R[1]/2-R[0]-R[2]);d=np.gradient(W,v)[N//10:];print(nm,x,N,'max W %.3e, min dW/dV %.3e at %.2f, max %.3e'%(W.max(),d.min(),v[N//10:][d.argmin()],d.max()),flush=True)
