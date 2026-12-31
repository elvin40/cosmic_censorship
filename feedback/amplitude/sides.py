"""Fate of (1+eps)*data of Z (cone of phase q, exterior continued by the series at C to x=1.15). ref.one: three classes at two resolutions. args: n q"""
import sys,os
n=sys.argv[1];q=sys.argv[2];eps=[.1,.03,.01,3e-3,1e-3]
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zline.py')).read().split("h=f(v)")[0]
sys.argv=['',n,q,'801']; exec(src)
for N in (801,1601):
    v,vp=ref.clus(xR,N,1.,1e-4,.6); h=f(v); print('solution',n,'phase',q,'N',N,[(s*e,('disperses','TRAPPED','unresolved')[ref.one(v,vp,(1+s*e)*h)[0]]) for s in (-1,1) for e in eps],flush=True)
