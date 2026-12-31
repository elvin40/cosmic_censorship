"""Threshold phenomenology with ref. thr = parameter search with the indicator 'all rays arrive' (used only to place amplitudes, not as a verdict)."""
from ref_copy import *;import sys
def arrive(v,vp,h):
    C,T,last=go(v,vp,h,jump=1e9)[2:5];return last>=len(v)-1 and np.max(C[:,8])<.05
def thr(v,vp,h,tol=1e-15):
    a=.3/np.ptp(h)
    if arrive(v,vp,a*h):
        while arrive(v,vp,a*h): a*=1.5
        lo,hi=a/1.5,a
    else:
        while not arrive(v,vp,a*h): a/=1.5
        lo,hi=a,a*1.5
    while hi-lo>tol*hi:
        m=(lo+hi)/2
        if m<=lo or m>=hi: break
        if arrive(v,vp,m*h): lo=m
        else: hi=m
    return lo
def cray(R,f,N=601,ex=.23,last=1e-8,core=.1):
    """critical ray = label with the largest K at arrival, followed to 1-s/s*=last with clustering. returns c and a function eps -> grid maker"""
    v,vp=lin(R,N);t=thr(v,vp,f(v),1e-6);c=None
    for q in 10.**-np.arange(2,1-np.log10(last),2):
        E=go(v,vp,t*(1-q)*f(v))[1];K=Klog(E,vp[::2])[0];j=int(np.argmax(K[:-2])) if c is None or 1 else 0;c=max(v[::2][j],1e-3*R)
        v,vp=clus(R,N,c,core*q**ex*c);t=thr(v,vp,f(v),1e-15)
    return c,lambda e:(lambda n:clus(R,n,c,core*e**ex*c))
