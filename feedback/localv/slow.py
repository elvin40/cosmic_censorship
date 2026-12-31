"""Threshold of slowly varying data phi = x*1/2 log((r^2+eps^2)/(r^2+A^2)) with many scales: largest x for which all rays up to R=1 arrive (two grids)."""
from data import *
def ok(x,eps,A,N):
    v,vp=grid(N,eps,A,A,.2);h=x*th(v,eps,A,.5,.1)[2]
    A_,E,C,T,last,n=go(v,vp,h,jump=1e9);return last==N-1 and np.nanmax(C[:,8])<.02, np.nanmax(C[:,8]),np.nanmax(C[:,4])
if __name__=='__main__':
    for n in (10,40,100):
        for N in (401,801):
            lo,hi=.1,1.5
            for _ in range(12):
                m=(lo+hi)/2
                if ok(m,.05*np.exp(-n),.05,N)[0]: lo=m
                else: hi=m
            print(n,N,lo,ok(lo,.05*np.exp(-n),.05,N),'L0 about',lo**2*n,flush=True)
