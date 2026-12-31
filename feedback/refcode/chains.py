"""Rerun of selected optimizer chains of review_four/c_E.py (their coefficients were not stored; the chains are deterministic). Saves coefficients to chains/<key>.npy."""
import os,sys;H=os.path.dirname(os.path.abspath(__file__));os.chdir(H+'/../review_four');sys.path.insert(0,'.')
import numpy as np,c_E
from opt import cma
from multiprocessing import get_context
os.makedirs(H+'/chains',exist_ok=True)
def job(a):
    b,f,K0,sd=a;p=H+'/chains/%s_%g_%g_%d.npy'%a
    if os.path.exists(p): return
    QC=1e9;g=np.random.default_rng(sd)
    def F(c):
        nonlocal QC
        try:
            q=c_E.val(c,b,f,K0,121)
            if q<QC: q=max(q,c_E.val(c,b,f,K0,201));QC=min(QC,q)
        except Exception: return 1e3
        return q if np.isfinite(q) else 1e3
    c,y=cma(F,g.normal(size=10)*(.05 if b[0]=='e' else 1),.05 if b[0]=='e' else .4,200,12,sd);np.save(p,c);print(a,y,flush=True)
if __name__=='__main__':
    J=[('e36',.9,.02,0),('two',.999,.02,0),('e30',.9,.02,1),('cos',.9,.02,1),('two',.999,.3,0),('e20',.9,.3,0),('e30',.999,.02,0),('e36',.999,.02,0)]
    with get_context('spawn').Pool(4) as p: p.map(job,J,1)
