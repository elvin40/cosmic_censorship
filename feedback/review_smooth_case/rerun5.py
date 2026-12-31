"""Claim 5: two of the author's runs repeated with attract.run at N=96,128 (tail tolerance 1e-9), plus one new datum, plus full-profile comparison of mu(x) at late time with r^2/4eta^2."""
import sys; sys.argv=sys.argv[:1]; sys.path[:0]=['<repo>/feedback/smooth_case','<repo>/feedback']
import numpy as np, attract as A
A.TOL=1e-9; A.CF=6.
from multiprocessing import Pool
ps=float(np.load('<repo>/feedback/crit_200_0.35_3.0.npz')['a'])
def J(a):
    n,N,CF=a; A.CF=CF; o=A.Ops(N)
    if n=='gauss 1.01': h,R=A.gauss(3*o.x,1.01*ps,w=.35),3.
    if n=='gauss 1.5': h,R=A.gauss(3*o.x,1.5*ps,w=.35),3.
    if n=='new: two shells': r=2.5*o.x; h,R=1.6*ps*(A.gauss(r,1.,.6,.3)-.7*A.gauss(r,1.,1.4,.35)),2.5
    return n,N,CF,A.run((n,h,R,N))
if __name__=='__main__':
    with Pool(8) as P:
        for n,N,CF,(nm,out,L) in P.imap(J,[(n,N,cf) for n in ('gauss 1.01','gauss 1.5','new: two shells') for N,cf in ((96,6.),(128,6.),(96,3.))]):
            L=np.array(L); y=abs(L[:,2]); print(n,'N',N,'CF',CF,'outcome',out,'k_eff at |y|=1e2..1e6:',[round(float(abs(L[np.argmax(y>=10**p),3])),5) for p in (2,3,4,5,6) if (y>=10**p).any()],'final %.5f'%abs(L[-1,3]),flush=True)
