"""Two-shell data phi = A1*s1(r) + A2*s2(r): threshold curve A2 = F(A1) for A1 below the threshold of shell 1.
A ray A -> A*(s1 + rho*s2) crosses the curve more than once iff F(A1)/A1 is not monotone decreasing on (0,A1*)."""
import numpy as np, json, sys, os
from multiprocessing import Pool
os.environ.setdefault('VECLIB_MAXIMUM_THREADS','1')
from evo import Ops,gauss
from convex import rk
OPS={}
def ops(N):
    if N not in OPS: OPS[N]=Ops(N)
    return OPS[N]
def run(h,R,N,mumax=.95,rmin=4e-3):
    o=ops(N);R0=R;mx=0
    while R>rmin*R0:
        b,g,gb=o.geo(h);mu=(1-gb/g).max();mx=max(mx,mu)
        if not np.isfinite(mu): return 9,mx
        if mu>mumax: return 1,mx
        h,R=rk(o,h,R,min(8./N**2,1./N)*R/gb[-1])
    return -1,mx
def data(A1,A2,N,p): r=ops(N).x*p['R'];return gauss(r,A1,p['r1'],p['w1'])+gauss(r,A2,p['r2'],p['w2'])
def out(A1,A2,N,p): return run(data(A1,A2,N,p),p['R'],N)[0]
def bis(f,a,b,n):
    for _ in range(n):
        c=(a+b)/2
        if f(c)==-1:a=c
        else:b=c
    return (a+b)/2
def F(a):
    A1,sgn,N,p,hi,n=a
    return A1,sgn,sgn*bis(lambda c:out(A1,sgn*c,N,p),0,hi,n)
P=dict(R=3.6,r1=1.0,w1=.3,r2=2.2,w2=.4)
if __name__=='__main__':
    N=int(sys.argv[1]);fn='shells_N%d.json'%N;ops(N)
    t1=bis(lambda c:out(c,0,N,P),0,4,18);t2=bis(lambda c:out(0,c,N,P),0,2,16);print('A1*',t1,'A2*',t2,flush=True)
    fr=[0,.2,.4,.6,.7,.8,.85,.9,.93,.95,.965,.975,.983,.989,.993,.996,.998,.999]
    res=[]
    with Pool(8) as pool:
        for x in pool.imap_unordered(F,[(q*t1,s,N,P,2.5*t2,15) for q in fr for s in(1,-1)]):
            res.append(x);json.dump(dict(P=P,N=N,A1s=t1,A2s=t2,F=sorted(res,key=lambda z:(z[1],z[0]))),open(fn,'w'))
    for s in(1,-1):
        print('sign',s)
        for a,_,f in sorted(z for z in res if z[1]==s): print('%.5f  A1/A1*=%.4f  |F|/A2*=%.5f  F/A1=%.5f'%(a,a/t1,abs(f)/t2,abs(f)/a if a else 0))
