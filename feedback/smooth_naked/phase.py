"""Smooth continuation from zeta0=-(k+A sqrt2 cos(2 pi m t/P)) or the threshold profile times lambda plus a mean: critical mean k_c(A). <zeta^2>=k^2+A^2=<a>."""
from ext import *
from multiprocessing import Pool
def run(k,osc,P,n=48,**kw): return ext(Cone(-k+osc,P),**kw)
def crit(q):
    name,A,P,m=q; n=48; t=grid(n,P); u=np.sqrt(2)*np.cos(2*np.pi*m*t/P) if name=='cos' else (lambda z:z/np.sqrt((z**2).mean()))(choptuik(n)); osc=A*u
    if run(0.,osc,P)[0]!='naked': return q,None
    a,b=0.,min(1.,2*A*A+.05)
    if run(b,osc,P)[0]=='naked': return q,('not trapped at k=%.3f'%b)
    for _ in range(22):
        k=(a+b)/2
        if run(k,osc,P)[0]=='naked':a=k
        else:b=k
    c=Cone(-a+osc,P); return q,(a,a/(a*a+A*A),abs(c.th).max(),abs(c.th).min(),run(a,osc,P)[2],run(b,osc,P)[0],c.ab)
def acrit(q):
    name,P,m=q;a,b=.05,.99;t=grid(64,P);u=np.sqrt(2)*np.cos(2*np.pi*m*t/P) if name=='cos' else (lambda z:z/np.sqrt((z**2).mean()))(choptuik(64))
    if run(0,b*u,P)[0]=='naked': return q,'naked up to A=%.2f'%b
    for _ in range(18):
        A=(a+b)/2
        if run(0,A*u,P)[0]=='naked':a=A
        else:b=A
    c=Cone(a*u,P);return q,(a,a*a,abs(c.th).max(),c.a.max())
if __name__=='__main__':
    with Pool(12) as p:
        print('critical mean: name A P harmonic | k_c, k_c/<zeta^2>, max|theta0|, min|theta0|, max mu on naked side, other side, <a>')
        for q,r in p.imap(crit,[(nm,A,P,1) for nm,P in (('cos',P0),('cos',P0/2),('cos',2*P0),('choptuik',P0)) for A in (.05,.1,.2,.3,.4,.5,.6214)]): print(q,np.round(r,5) if isinstance(r,tuple) and len(r)>5 and not isinstance(r[5],str) else r,flush=True)
        print('zero mean: critical amplitude A, A^2=<zeta^2>, max|theta0|, max a')
        for q,r in p.imap(acrit,[(nm,P,1) for nm,P in (('cos',P0/4),('cos',P0/2),('cos',P0),('cos',2*P0),('cos',4*P0),('choptuik',P0))]): print(q,r,flush=True)
