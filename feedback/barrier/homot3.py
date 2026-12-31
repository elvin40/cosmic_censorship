"""Short-period interiors (P=P0/2) and others that need a finer grid: count outside |z|=exp(1.05 chi H), eps=0,1; two grids."""
from homot2 import *
def job3(q):
    nm,X,d=q; b=make(nm,X,d,n=960); a=b.amean(); be=.8*a/(1-a); chi=majorant(b,False,0.); R=np.exp(1.05*chi*b.H); Z=[np.linalg.eigvals(p) for p in b.map(be,(0.,1.))]; z=Z[1][np.argsort(-abs(Z[1]))][:3]
    return '%-10s X=%.0f d=%.3f <a>=%.4f chi=%.4f outside: eps0 %d eps1 %d | rates '%(nm,X,d,a,chi,(abs(Z[0])>R).sum(),(abs(Z[1])>R).sum())+' '.join('%.4f(angle %.2f)'%(np.log(abs(w))/b.H,abs(np.angle(w))/np.pi) for w in z)
if __name__=='__main__':
    with Pool(6) as p:
        for r in p.imap_unordered(job3,[(n,X,d) for n in ('rough 9','rough 33','rough 6','rough 18','rough 3','rough 27','rough 30','rough 21','rough 25') for X,d in ((20.,.03),(20.,.02),(30.,.03))],1): print(r,flush=True)
