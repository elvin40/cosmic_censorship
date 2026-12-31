"""Mixed derivatives of W=1-e^{-K} in the data at zero amplitude: h = sum a_i f_i, W = sum_n P_n(a), P_n homogeneous of degree 2n. Coefficients of all monomials of P_1, P_2, P_3 (two profiles) and P_1, P_2 (m profiles) by exact polynomial interpolation.
Labels: arrival (v,v) and fixed cones (y,.) with y=0.1,0.5. Profiles: increasing (smooth steps, ramps) or general."""
from ser import *;from flds import rnd,G;import itertools as it
from math import comb,factorial
from multiprocessing import get_context
import sys;N=int(sys.argv[1]);v=np.linspace(0,1,N);q0=(N-1)//100
def W(h,M): # list of arrays [label, n]
    o=[]
    C,_=run(v,zero(v,h,M),1,N-1);o.append(-expm(C)[8*q0::q0,1:])
    for i in (10,50): _,K=run(v,zero(v,h,M),1,i*q0);o.append(-expm(K)[(i+4)*q0::q0,1:])
    return np.concatenate(o)
def two(sd):
    g=np.random.default_rng(sd);inc=sd%2==0
    def f():
        if not inc: return rnd(g)(v)
        n=g.integers(1,4);return sum(g.uniform(.1,1)*(np.tanh((v-c)/w)) for c,w in zip(g.uniform(0,1,n),g.uniform(.04,.5,n)))
    a,b=f(),f();a/=np.ptp(a);b/=np.ptp(b);M=4;x=np.linspace(0,1,2*(M-1)+1);S=np.array([W(np.cos(np.pi*t/2)*a+np.sin(np.pi*t/2)*b,M) for t in x]);o=[]
    for n in range(1,M):
        d=2*n;A=np.array([[np.cos(np.pi*t/2)**(d-k)*np.sin(np.pi*t/2)**k for k in range(d+1)] for t in x]);c=np.linalg.lstsq(A,S[:,:,n-1],rcond=None)[0];s=abs(c).max(0)+1e-300;j=np.unravel_index((c/s).argmin(),c.shape);o.append((float((c/s).min()),int(j[0]),int(j[1])))
    return sd,inc,o
def poly(sd):
    g=np.random.default_rng(sd);m=6;c=np.linspace(.08,.9,m)+g.uniform(-.04,.04,m);w=g.choice([.03,.08]);F=[np.tanh((v-x)/w)/2 for x in c];ex_=[e for e in it.product(range(5),repeat=m) if sum(e)==4]
    P=g.uniform(0,1,(len(ex_)+30,m));S=np.array([W(p@np.array(F),3)[:,1] for p in P]);A=np.array([[np.prod(p**np.array(e)) for e in ex_] for p in P]);q,res,_,sv=np.linalg.lstsq(A,S,rcond=None);s=abs(q).max(0)+1e-300;z=(q/s);i=np.unravel_index(z.argmin(),z.shape);return sd,w,float(z.min()),ex_[i[0]],int(i[1]),'fit residual %.1e'%(abs(A@q-S).max()/abs(S).max()),'cond %.0e'%(sv[0]/sv[-1])
if __name__=='__main__':
    with get_context('fork').Pool(4) as p:
        if N<=201:
            for q in p.imap(poly,range(2)): print(N,*q,flush=True)
        # single worst coefficient of seed 1: a1^3 a2 at arrival label 21 -> v=.29, two steps only
        c=np.linspace(.08,.9,6)+np.random.default_rng(1).uniform(-.04,.04,6);F=[np.tanh((v-x)/.03)/2 for x in c[:2]];x=np.linspace(0,1,5);S=np.array([W(np.cos(np.pi*t/2)*F[0]+np.sin(np.pi*t/2)*F[1],3)[:,1] for t in x]);A=np.array([[np.cos(np.pi*t/2)**(4-k)*np.sin(np.pi*t/2)**k for k in range(5)] for t in x]);q=np.linalg.solve(A,S);print(N,'steps at',c[:2],'label v=.29: coefficients of a^(4-k)b^k in W_2:',q[:,21],flush=True)
