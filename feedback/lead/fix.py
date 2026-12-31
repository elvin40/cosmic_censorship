"""Tuning on ONE fixed grid (dense for initial radius 2.8 to 5.6), so u* is a smooth function of the direction except at true jumps."""
from ev2 import *
def fgrid(N,a=2.8,b=5.6,R=8.,frac=.75):
    n=int(N*frac); n1=int((N-n)*.55); n2=N-n-n1; return np.r_[np.arange(1,n1+1)*a/n1,a+(b-a)*np.arange(1,n+1)/n,b+(R-b)*np.arange(1,n2+1)/n2]
def tune(c,r,lo,hi,tol=1e-15,mth=.9):
    f=lambda A:run(r,data(c,A,r),NS,mth,False)[0]; w=hi-lo
    while f(lo)==1: lo-=w;w*=2
    w=hi-lo
    while f(hi)!=1: hi+=w;w*=2
    lo,hi=bis(f,lo,hi,tol); a=run(r,data(c,lo,r),NS,mth); b=run(r,data(c,hi,r),NS,mth); return dict(c=c,lo=lo,hi=hi,r=r,a=a,b=b,us=b[1],v=r[min(b[2],len(r)-1)])
def pr(q): return 'A %.13f u* %.6f v %.4f '%(q['lo'],q['us'],q['v'])+' '.join('(%s|%s|%s)'%tuple(x[1:]) for x in show(q)[1:])
