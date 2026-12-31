"""Killing defect min |L_V g|/|V| over V=e^{-cw s}v(y), scan over the weight cw, using only points |y|<rmax (inside the ring)."""
from pinsearch import *; from ident import defect
VS='<repo>/feedback/vertex_search/'
def scan(S,c,rmax,m,cws): 
    w=S.w.copy(); S.w=np.where(np.hypot(S.x,S.z)<rmax,w,0); r=[defect(S,c,cw,m)[::-1] for cw in cws]; S.w=w; return np.array(r)
if __name__=='__main__':
    cw=np.round(np.arange(-1.,2.61,.1),3)
    for nm,n,f in (('E97',10,OUT+'E_97.npy'),('KN137',12,VS+'cand137_12.npy'),('KN137 n=14? no, n=10',10,VS+'cand137_10.npy')):
        c=np.load(f).astype(float); S=Solver(n,True)
        for rm in (.6,.8):
            d=scan(S,c,rm,8,cw); i=np.argsort(d[:,0])[:5]; print(nm,'rmax',rm,'smallest defects',[(float(cw[k]),[float('%.2g'%v) for v in d[k]]) for k in i],flush=True)
        KPin(S,(0,0)); print('  kappa',[float(q[0]) for q in axis_kappa(S,c)])
