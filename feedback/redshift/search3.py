"""Longer search for the infimum of kappa/(exp(2K)-1) at arrival (target C of search2.py), more bases, floors .1 and 1.5; also 'P': the same quantity where the field is made of steep fronts (step) and 28 narrow pulses (fine).
search3.py nsteps -> s2_*.csv, search3.log"""
import time
from multiprocessing import get_context
import search as S, search2 as S2
from red import *
old=S.basis
def basis(b,N):
    if b=='step': r=grid(6.,N);B=[(1-np.tanh((r-c)/w))/2 for c in np.linspace(.6,5,9) for w in (.05,.3)]
    elif b=='fine': r=grid(6.,N);B=[G(r,c,.12) for c in np.linspace(.3,5.5,28)]
    elif b=='pow': r=grid(6.,N);B=[np.abs(r-3.)**p*np.where(r<3,1,0)*np.exp(-((r-3)/2)**2)*(1 if q is None else q(x*np.log(np.abs(r-3)+.01))) for p in (0,.1,.3) for x in (1.,2.,4.) for q in (np.cos,np.sin)]
    else: return old(b,N)
    return r,np.array(B)
S.basis=basis
if __name__=='__main__':
    n=int(sys.argv[1]);t0=time.time()
    with get_context('fork').Pool(12) as p:
        for q_ in p.imap_unordered(S2.chain,[(b,'C',FL,s,n) for s in (1,2) for b in ('lin','fine','step','pow','osc','log') for FL in (.1,1.5)]): print(q_,round(time.time()-t0),flush=True)
