"""Trace formula for time-independent profiles h(x) (solutions or not), label of the center, constants removed:
 sum_j (lam_j-lam0_j) = 3[a_C+int_0^1 aB/x^2 dx], lam0_j = 2a_C-1-j(1-a_C) (Abel sum, analytic functions).  usage: trace_static.py"""
import os,sys; sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../ladder',D+'/../cone_from_equation']
import numpy as np, full
from kernel import selfsim
def run(nm,hf,ks=(28,36)):
    out=[]
    for k in ks:
        o=full.S(9,1,k,5.,X1=1.); y=o.x; h=hf(y); f,J=o.rhs(h[None],True); t,G,B=[q[0] for q in o.fields(h[None])]; a=G/B-1; n=len(y); assert (B-y)[:-1].min()>0
        Ga=o.I@((2*t*o.xi)[:,None]*(np.eye(n)-o.A)); m=Ga-(o.A@(G[:,None]*Ga))/B[:,None]; b1=o.I[-1]@(((1+a)*o.xi)[:,None]*m); V=B*(o.D@h)+(G-B)*t*o.xi; Jc=J[0]+np.outer(V,b1)
        w=np.linalg.eigvals(Jc[1:,1:]-Jc[:1,1:]); w=w[np.argsort(-w.real)]
        q=a*B*o.xi**2; q[0]=(o.D@(o.D@a))[0]/2*B[0]; d=(B*o.xi**2)*((1+a)*t*t-a); d[0]=((o.D@t)[0]**2-(o.D@(o.D@a))[0]/2)*B[0]
        T=3*(a[-1]+o.I[-1]@q); T2=3*o.I[-1]@d; out.append((w,a[-1],T,T2,d.min()))
    w,aC,T,T2,dm=out[-1]; v=out[0][0]; l0=2*aC-1-np.arange(len(w))*(1-aC); good=0
    while good<len(v) and min(abs(w[good]-v))<1e-5*(1+abs(w[good])): good+=1
    S=np.cumsum(w.real-l0); print('%-14s a_C %.4f min of diagonal %.3f trace %.6f (direct %.6f) | converged %d | rates %s\n    partial sums %s'%(nm,aC,dm,T,T2,good,np.round(w[:good],3),np.round(S[:good],5)),flush=True)
if __name__=='__main__':
    for K in (1/3,.5761319757,.6968848):
        x,th,a,B,sg=selfsim(K); P=np.polynomial.Chebyshev.fit(np.r_[-x[::-1],x][[*range(0,3996),*range(4006,8002)]],np.r_[(sg/x)[::-1],sg/x][[*range(0,3996),*range(4006,8002)]],40,domain=[-1,1]); Q=P.integ(); run('K=%.4f'%K,lambda y:Q(y)-Q(0))
    for i,(c) in enumerate(([1.],[2.],[1.,-1.5],[0,2.],[1.5,-3,1.],[.5,0,-2.])): run('poly %s'%c,lambda y:sum(q*y**(j+1) for j,q in enumerate(c)))
