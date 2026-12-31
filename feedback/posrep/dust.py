"""(B) for null dust: S_v = sigma A(v)/(v+a-S), A>=0 nondecreasing, power series in sigma by RK4; Hankel tests for w=S_v."""
import sys;sys.path[:0]=['../refcode'];from hank import hk;import numpy as np
n=6
def mulS(a,b): return np.array([sum(a[i]*b[k-i] for i in range(k+1)) for k in range(n+1)])
def inv(b):
    c=np.zeros(n+1);c[0]=1/b[0]
    for k in range(1,n+1): c[k]=-sum(b[i]*c[k-i] for i in range(1,k+1))/b[0]
    return c
def w(v,S,A,a):
    d=-S.copy();d[0]+=v+a;q=inv(d);return np.r_[0,A*q[:-1]]
g=np.random.default_rng(0);best=[9]*4;arg=[None]*4
for t in range(1500):
    a=np.exp(g.uniform(-4,0));N=120;ks=g.uniform(0,1,4);am=np.exp(g.normal(size=4)*2);sm=np.exp(g.uniform(-4,-1));A=lambda v:sum(q*(1/(1+np.exp(-(v-k)/sm))) for q,k in zip(am,ks));S=np.zeros(n+1);dv=1/N
    for i in range(N):
        v=i*dv;k1=w(v,S,A(v),a);k2=w(v+dv/2,S+dv/2*k1,A(v+dv/2),a);k3=w(v+dv/2,S+dv/2*k2,A(v+dv/2),a);k4=w(v+dv,S+dv*k3,A(v+dv),a);S=S+dv/6*(k1+2*k2+2*k3+k4)
        if i%20==19:
            W=w(v+dv,S,A(v+dv),a)[1:];q=hk(W[None])
            for m in range(4):
                if q[m][0]<best[m]: best[m]=float(q[m][0]);arg[m]=(round(v+dv,2),float('%.3g'%a),np.round(ks,2).tolist(),np.round(am,2).tolist(),float('%.2g'%sm))
for m in range(4): print(('H0_2','H0_3','H1_2','H1_3')[m],'%.3e'%best[m],arg[m])
