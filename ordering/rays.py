"""Amplitude sweeps A*h for random profiles: count outcome switches on a grid of A/Ac (first switch Ac by bisection)."""
import numpy as np, json
from multiprocessing import Pool
from shells import run,bis,ops
from evo import gauss
N=64;R=3.
def prof(seed):
    g=np.random.default_rng(seed);r=ops(N).x*R;n=g.integers(1,5);h=0*r;L=[]
    for _ in range(n):
        c=(g.normal(),g.uniform(.5,1.9),g.uniform(.15,.4));L.append(c);h=h+gauss(r,c[0]/c[1]**2,c[1],c[2])
    return h,L
G=np.concatenate([np.linspace(.1,.9,9),1-np.array([.05,.03,.02,.01,.005,.002,.001]),1+np.array([.001,.002,.005,.01,.02,.03,.05,.07]),np.linspace(1.1,2,19),[2.5,3,4]])
def job(s):
    h,L=prof(s);f=lambda c:run(c*h,R,N)[0]
    hi=.01
    while f(hi)==-1: hi*=1.3
    ac=bis(f,hi/1.3,hi,16) if hi>.01 else hi
    G1=np.sort(G);o=[f(ac*z) for z in G1];return dict(seed=s,L=L,Ac=ac,out=[int(x) for x in o],switches=int(np.sum(np.diff(o)!=0)))
if __name__=='__main__':
    ops(N);res=[]
    with Pool(8) as p:
        for x in p.imap_unordered(job,range(64)): res.append(x);json.dump(res,open('rays.json','w'))
    from collections import Counter;print('switch counts',Counter(x['switches'] for x in res),'failures',sum(9 in x['out'] for x in res));print([x for x in res if x['switches']!=1][:3])
