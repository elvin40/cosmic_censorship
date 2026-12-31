"""random errors of relative size sz in all unknown functions and in the period; both solutions. K=16"""
from refdata import *; from multiprocessing import get_context
def go(a):
    nm,sz,seed=a; h,x,H,XL=(load_thr if nm=='thr' else load_lead)(); ln=np.load('sol/lines_%s.npz'%nm)['ln']; K=16; s=Two(K,ln=ln,xm=.4 if nm=='thr' else .2); u=from_h(s,h,x,H,XL); r=np.random.default_rng(seed); d=np.exp(-.5*np.arange(K))
    for q in (s.iA,s.iB): n=r.standard_normal(2*K)*np.r_[d,d]; u[q]+=sz*np.linalg.norm(u[q])*n/np.linalg.norm(n)
    n=r.standard_normal(2*K-1)*np.r_[d,d[1:]]; u[s.iN]+=sz*np.linalg.norm(u[s.iN])*n/np.linalg.norm(n); u[-1]*=1+sz*r.choice([-1,1])
    try: r0=np.linalg.norm(s.res(u))
    except Exception: return a,None,'start outside the domain (march fails)'
    try: v,tr,ok=s.newton(u,verb=False,it=40,maxstep=.3); return a,r0,(ok,tr[-1][0],2*v[-1])
    except Exception as e: return a,r0,'failed '+repr(e)[:50]
if __name__=='__main__':
    with get_context('fork').Pool(5) as P:
        for r in P.imap(go,[(nm,sz,sd) for nm in ('thr','lead') for sz in (.01,.03,.05,.1) for sd in range(8)]): print(*r,flush=True)
