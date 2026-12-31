"""Largest mean of zeta with a smooth, not trapped continuation: finer grid near A=0.5, two resolutions."""
from phase import *
import warnings; warnings.filterwarnings('ignore')
def j(q): P,A,k,n=q; return q,run(k,A*2**.5*np.cos(2*np.pi*grid(n,P)/P),P,n,s0=1e-5,rtol=1e-9,atol=1e-11,smax=40)[0]
if __name__=='__main__':
    Q=[(P,A,k,n) for P in (P0/16,P0/8,P0/2,P0) for A in (.46,.48,.5,.51,.52,.54,.56) for k in np.arange(.28,.66,.02) for n in (64,128)]
    with Pool(14) as p: R=dict(p.imap_unordered(j,Q,8))
    for P in (P0/16,P0/8,P0/2,P0):
        for A in (.46,.48,.5,.51,.52,.54,.56): print('P/P0 %.4f A %.2f k=0.28..0.64:'%(P/P0,A),*(''.join({'naked':'N','trapped (mu->1)':'t','w>=1':'w','fail':'?'}[R[(P,A,k,n)]] for k in np.arange(.28,.66,.02)) for n in (64,128)),flush=True)
