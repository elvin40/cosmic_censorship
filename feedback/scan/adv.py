"""Exploratory (added after the protocol). Data h = S*sum a_i A_i G(r;c_i,.35), c_i=1,1.5..4.5, |a|=1. S(a)=first collapse amplitude.
Part 1 (seeds 0..NL-1): random a; scan 61 log values + 60 values within 1e-4..0.3 of the threshold; report the number of outcome changes.
Part 2: chains that maximize |grad_a ln S| (tangent to |a|=1). margin = 1/sqrt(1+|grad|^2) = cosine between a and the normal of the threshold surface; H fails locally if it is <= 0, so the margin must approach 0 before a failure.
Usage: adv.py scan NL | adv.py climb nsteps -> csv (resumed)"""
import csv,json,os,sys
from multiprocessing import get_context
from ev import *
N=600;R=6.3;r=grid(R,N);CS=np.arange(1,4.6,.5)
def thr(v,g=None,tol=1e-6):
    f=lambda A:run(r,A*v)[0]==1
    if g is None:
        A=.05
        while not f(A):A*=1.1
        lo,hi=A/1.1,A
    else:
        lo,hi=g*.99,g*1.01
        while f(lo):lo*=.98
        while not f(hi):hi*=1.02
    return bis(lambda A:int(f(A)),lo,hi,tol)[1]
B=[G(r,c,.35) for c in CS];AI=[thr(b) for b in B];M=np.array([a*b for a,b in zip(AI,B)])
S=lambda a,g=None,tol=1e-6:thr(a@M,g,tol)
def scan(seed):
    a=np.random.default_rng(seed).normal(size=8);a/=np.linalg.norm(a);v=a@M;s0=S(a);d=10**np.linspace(-4,-.5,30)
    s=np.sort(np.r_[s0/10*30**(np.arange(61)/60),s0*(1-d),s0*(1+d)]);o=[run(r,x*v)[0] for x in s];return seed,s0,sum(p!=q for p,q in zip(o,o[1:])),sum(q not in(0,1) for q in o)
def grad(a,s0):
    e=.01;g=np.array([(np.log(S(a+e*u,s0))-np.log(S(a-e*u,s0)))/(2*e) for u in np.eye(8)]);return g-a*(g@a)
def climb(z):
    seed,n=z;g0=np.random.default_rng(1000+seed);F=f'climb_{seed}.csv';rows=[[float(x) for x in l] for l in csv.reader(open(F))] if os.path.exists(F) else []
    if rows: b=max(rows,key=lambda q:q[1]);a=np.array(b[3:]);best=b[1];s0=b[2]
    else: a=g0.normal(size=8);a/=np.linalg.norm(a);s0=S(a);best=np.linalg.norm(grad(a,s0))
    g0=np.random.default_rng(5000+seed+100*len(rows));sig=.3
    with open(F,'a',newline='') as fh:
        for k in range(len(rows),n):
            t=a+sig*g0.normal(size=8)/8**.5;t/=np.linalg.norm(t);st=S(t);gt=np.linalg.norm(grad(t,st))
            if gt>best: a,best,s0=t,gt,st;sig=min(.5,sig*1.5)
            else: sig=max(.01,sig*.93)
            csv.writer(fh).writerow([k,repr(float(best)),repr(float(s0))]+[repr(float(x)) for x in a]);fh.flush()
    return seed,best,1/np.hypot(1,best),s0,[round(float(x),4) for x in a]
if __name__=='__main__':
    n=int(sys.argv[2])
    with get_context('fork').Pool(8) as p:
        if sys.argv[1]=='scan':
            F='adv_scan.csv';done={int(l[0]) for l in csv.reader(open(F))} if os.path.exists(F) else set()
            with open(F,'a',newline='') as fh:
                for q in p.imap_unordered(scan,[i for i in range(n) if i not in done]): csv.writer(fh).writerow(q);fh.flush()
            D=[l for l in csv.reader(open(F))];print('lines',len(D),'changes histogram',{k:sum(int(l[2])==k for l in D) for k in range(8)},'more than one',[l for l in D if int(l[2])!=1][:40])
        else:
            for q in p.imap_unordered(climb,[(i,n) for i in range(8)]): print(q,flush=True)
