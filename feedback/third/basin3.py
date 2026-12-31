"""recovery of the two known solutions from random relative errors sz in the central field and in H (K=8)"""
from dn import *; from multiprocessing import get_context; import sys,time
np.seterr(all='ignore')
K,nt=8,48
def go(a):
    f,sz,sd=a; s=DN(K,nt); c,H,_=from_two(s,'sol/%s.npz'%f); r=np.random.default_rng(sd); d=np.exp(-.4*np.arange(K)); n=r.standard_normal(2*K)*np.r_[d,d]; c=c+sz*np.linalg.norm(c)*n/np.linalg.norm(n); H*=np.exp(sz*r.uniform(-1,1)); t=time.time()
    try: u,tr,st=s.newton(c,H,it=40)
    except FloatingPointError as e: return a,'nocone'
    return a,'P0 %.2f'%(2*H),st,len(tr),'res %.1e -> %.1e P %.5f a %.5f'%(tr[0][0],tr[-1][0],tr[-1][1],tr[-1][2]) if tr else '','%.0fs'%(time.time()-t)
if __name__=='__main__':
    with get_context('fork').Pool(8) as P:
        for r in P.imap(go,[(f,sz,sd) for f in ('thr_two','second_K64') for sz in (0,.05,.15,.4) for sd in range(6 if sz else 1)]): print(*r,flush=True)
