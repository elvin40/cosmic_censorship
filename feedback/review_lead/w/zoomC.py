"""Restart family on the slice u0: h = B + a*DA + b*DI' + c*DJ' (DI', DJ' = DI, DJ minus their projection on DA). Threshold in a on a fixed grid of rays; jump of u* in b at fixed c."""
from ev4 import *; from scipy.interpolate import CubicSpline; import json,os
from multiprocessing import get_context
_z=np.load('sliceB_12000.npz'); _r=_z['r']; _D=_z['D'].copy(); K1=_D[1]@_D[0]/(_D[0]@_D[0]); K2=_D[2]@_D[0]/(_D[0]@_D[0]); _D[1]-=K1*_D[0]; _D[2]-=K2*_D[0]
F=CubicSpline(_r,np.vstack([_z['B'],_D]).T); U0=float(_z['U0'])
def rgrid(N,a=.4,b=1.35,R=1.5426,frac=.85):
    n=int(N*frac); n1=int((N-n)*.6); n2=N-n-n1; return np.r_[np.arange(1,n1+1)*a/n1,a+(b-a)*np.arange(1,n+1)/n,b+(R-b)*np.arange(1,n2+1)/n2]
class Fam:
    def __init__(s,r,th=np.empty(0)): s.r=r; s.M=F(r); s.th=th
    def h(s,a,b,c): return s.M@np.array([1.,a,b,c])
    def f(s,a,b,c): return run(s.r,s.h(a,b,c),NS,.9,False,1.,s.th)[0]
    def _b(s,b,c,lo,hi,tol,th):
        f=lambda a:int(run(s.r,s.h(a,b,c),NS,.9,False,1.,th)[0]!=0); w=max(hi-lo,1e-12)
        while f(lo)==1: hi=lo; lo-=w; w*=2
        while f(hi)!=1: lo=hi; hi+=w; w*=2
        while hi-lo>tol:
            m=(lo+hi)/2
            if m<=lo or m>=hi: break
            if f(m)==1: hi=m
            else: lo=m
        return lo,hi
    def tune(s,b,c,a0=0.,w=1e-5,tol=1e-21):
        lo,hi=s._b(b,c,a0-w,a0+w,1e-10 if len(s.th) else tol,np.empty(0))       # free steps
        if len(s.th): lo,hi=s._b(b,c,lo,hi,tol,s.th)                              # prescribed step fractions
        o=run(s.r,s.h(hi,b,c),NS,.9,True,1.,s.th); return dict(a=hi,b=b,c=c,us=o[1],v=float(s.r[min(o[2],len(s.r)-1)]),o=o)
def sched(r,b,c,a0=0.,w=1e-5,cut=6.):
    q=Fam(r).tune(b,c,a0,w,1e-14); H=q['o'][3]; T=-np.log(np.maximum(q['us']-H[:,0],1e-300)); return H[:int(np.argmax(T>cut)),6]
def summ(q):
    s=show(dict(b=q['o'],us=q['us'])); return ' '.join('(%s|%s|%s)'%tuple(x[1:]) for x in s[1:])
def J(a):
    b,c,N=a; q=Fam(rgrid(N)).tune(b,c); return b,c,q['a'],q['us'],q['v'],summ(q)
if __name__=='__main__':
    b0,b1,nb_,c0,c1,nc,N=map(float,sys.argv[1:8]); L=[(b,c,int(N)) for c in np.linspace(c0,c1,int(nc)) for b in np.linspace(b0,b1,int(nb_))]
    print('K1 K2',K1,K2,abs(_D[1]).max(),abs(_D[2]).max())
    with get_context('fork').Pool(8) as P:
        for x in P.imap(J,L): print('b %.3e c %.3e a %.12f u*-u0 %.5f v %.4f %s'%x,flush=True)
