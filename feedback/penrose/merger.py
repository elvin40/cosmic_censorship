"""No free functions: superposed Kerr-type holes. Bisect the overall scale to the point where a common horizon first forms.
Prints margin and R = margin/beta just before, and the margin of the common horizon just after."""
import os
os.environ.setdefault('VECLIB_MAXIMUM_THREADS','1')
import numpy as np, multiprocessing as mp
from solver import Data, margin
def ev(m,q,c1,c2,n=36):
    p=dict(mu1=m,mu2=q*m); 
    for k,mu,c in ((1,m,c1),(2,q*m,c2)):
        M=mu/np.sqrt(1-c*c); p[f'J{k}']=c*M*M; p[f'kerr{k}']=(M,c*M) if c else None
    d=Data(p,n,n)
    try: h=d.horizon(0,44)
    except ValueError: return 'separate',None,None,None     # unresolved: treat as still separate
    b=min(a[0] for a in h[2])/h[0]; g=margin(d,h)[0]; return h[1],g,g/b,d.J/d.M**2
def job(a):
    q,c1,c2=a; lo,hi=.4/(1+q)*2,3.9
    for _ in range(9):
        m=(lo+hi)/2; k=ev(m,q,c1,c2)[0]
        if k=='common': hi=m
        else: lo=m
    x=ev(lo*.995,q,c1,c2,44); y=ev(hi*1.002,q,c1,c2,44)
    return a,lo,x,y
if __name__=='__main__':
    J=[(q,c1,c2) for q in (1.,.6,.3,.1) for c1,c2 in ((0,0),(.5,.5),(.5,-.5),(.9,.9),(.9,-.9),(.9,0))]
    with mp.Pool(6) as p:
        for a,m,x,y in p.imap(job,J): print('mu2/mu1 %.1f chi %.1f %.1f'%a,'mu1_crit %.3f | before:'%m,x[0],'margin',x[1] and '%.4f R %.4f J/M2 %.3f'%x[1:],'| after:',y[0],'margin',y[1] and '%.5f'%y[1],flush=True)
