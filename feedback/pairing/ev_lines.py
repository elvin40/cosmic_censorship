"""Test lines and thresholds (dn.py). Control pulse, pulse pair of opposite sign, core and far shell, random fields."""
import sys,os
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H+'/../review_scan',H+'/../scan']
import dn,numpy as np
from ev import G,gauss
def thr(v,h,tol=1e-7):
    a=.01/np.abs(h).max()
    while dn.run(v,a*h)[0]==0:a*=1.1
    lo,hi=a/1.1,a
    while hi-lo>tol*hi:
        m=(lo+hi)/2
        if dn.run(v,m*h)[0]==0: lo=m
        else: hi=m
    return lo
def multi(seed,R=4.,n=9):
    a=np.random.default_rng(seed).normal(size=n);return lambda r:sum(x*np.cos(np.pi*k*r/R) for k,x in enumerate(a))*np.exp(-(r/(.7*R))**4)
def L():
    d={'control':(3.,lambda r:gauss(r,1.,.35)),'pair':(5.2,lambda r:G(r,1,.3)-.55*G(r,2.2,.5)),'far':(6.2,lambda r:G(r,1,.3)+.05*G(r,5,.4)),
       'ker':(3.,lambda r:.4*G(r,.1,.04)/4-(1-2*r)*np.exp(-(r/2.2)**8)),'inner':(2.,lambda r:G(r,.45,.1)-.9*G(r,1.,.3))}
    for k in range(6): d['rand%d'%k]=(4.,multi(k))
    return d
def few():
    o={}
    for k in ('control','rand1'):
        R,f=L()[k];v=np.linspace(0,R,801);s=thr(v,f(v+1e-300))
        for x in (.6,.95): o[k+' %.2f'%x]=(R,f,x*s)
    return o
