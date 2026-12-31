"""Controls: (1) threshold solution: cone table of gr-qc/0304070 in, future-cone average out. (2) constant data: window of the rough coefficient against css_exterior.log."""
from ext import *
if __name__=='__main__':
    for n,s0,tol in ((32,1e-5,1e-8),(64,1e-5,1e-8),(96,1e-5,1e-8),(64,1e-4,1e-10),(64,1e-6,1e-10)):
        c=Cone(choptuik(n),P0); w,s,mm,d=ext(c,s0=s0,rtol=tol,atol=tol/100); print('threshold n',n,'s0',s0,'<a> %.6f max|theta0| %.4f max|q1| %.4f'%(c.ab,abs(c.th).max(),abs(c.q1).max()),w,'max mu exterior %.5f (cone %.5f)'%(mm,1-c.N.min()),'<a>_FC %.4e <th^2>_FC %.4e published 1.4710e-6'%(d['aFC'],(d['thFC']**2).mean()),'tail %.1e'%d['tail'],flush=True)
    for K in (.05,.1,.2,.3,.32,.34,.4):
        c=Cone(-np.sqrt(K)*np.ones(8),P0); f=lambda C:ext(c,rough=-C/np.sqrt(K),s0=1e-7,smax=60)
        print('K',K,[(C,f(C)[0]) for C in (0,.5)],end=' ')
        def edge(a,b,sg):
            for _ in range(26):
                m=(a+b)/2; r=f(m); hit=(r[0]!='naked') and r[3]['neg']==sg
                if hit:a=m
                else:b=m
            return b
        lo=edge(0.,6.,1);hi=edge(6.,0.,-1); print('window lo %.5f hi %.5f width %.3e'%(lo,hi,hi-lo),f((lo+hi)/2)[0],flush=True)
