"""(1) Smooth continuation: all naked points on a (k,A) grid for several periods; largest |mean zeta|. (2) rough continuations with constant coefficient near k^2=1/3 with modulation A: width of the naked window."""
from phase import *
import warnings; warnings.filterwarnings('ignore')
def pt(q):
    P,k,A=q; t=grid(32,P); r=ext(Cone(-k+A*2**.5*np.cos(2*np.pi*t/P),P),s0=1e-4,smax=20); return q,r[0]
def win(q):
    K,A,P=q; n=32; t=grid(n,P); k=K**.5; c=Cone(-k+A*2**.5*np.cos(2*np.pi*t/P),P); f=lambda C:ext(c,rough=-C/k,s0=1e-7,smax=60)
    def edge(a,b,sg):
        for _ in range(30):
            m=(a+b)/2; r=f(m)
            if r[0]!='naked' and r[3]['neg']==sg:a=m
            else:b=m
        return b
    lo=edge(-3.,6.,1);hi=edge(6.,-3.,-1); r=f((lo+hi)/2); return q,(lo,hi,hi-lo,r[0],r[2])
if __name__=='__main__':
    with Pool(14) as p:
        ks=np.arange(.02,1.,.04); As=np.arange(0,.96,.05)
        for P in (P0/8,P0/2,P0,2*P0):
            R=dict(p.imap(pt,[(P,k,A) for k in ks for A in As],8)); nk=[q for q in R if R[q]=='naked']; m=max(nk,key=lambda q:q[1]); print('P/P0 %.3f'%(P/P0),'naked points',len(nk),'largest mean k=%.2f at A=%.2f'%m[1:],'largest <zeta^2> %.3f'%max(q[1]**2+q[2]**2 for q in nk),'largest k/<zeta^2> %.3f'%max(q[1]/(q[1]**2+q[2]**2) for q in nk),flush=True)
            for A in As[::2]: print('   A=%.2f'%A,''.join('N' if R[(P,k,A)]=='naked' else {'trapped (mu->1)':'t','w>=1':'w','fail':'?'}[R[(P,k,A)]] for k in ks),flush=True)
        print('rough window: K=k^2, A, P | C lo, C hi, width, middle, max mu')
        for q,r in p.imap(win,[(K,A,P) for P in (P0/8,P0/2,P0) for K in (.3,.33,.34,.36,.4) for A in (0.,.1,.2,.3)]): print(np.round(q,4),r,flush=True)
