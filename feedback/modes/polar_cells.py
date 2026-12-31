"""NUMERICAL: polar l=3, weights p3b.npz.w.npz: margin of the best null form at times between the 12 sampled ones, and on short sg cells, on a finer s grid"""
from pcert import *
z=np.load('p3b.npz.w.npz',allow_pickle=True); w=list(z['w']); dw=w[0].shape[0]-1; print('joint margin',float(z['bt']))
for sg,ns in (([0.],18),([0.],32),([.26],18),([.26],32),([2.],32),([4.45],32),([0.,.013],32),([2.,2.013],32)):
    best=-9; D=None
    for it in range(2):
        r=problem(12,sg,D=D,wfix=w,nh=3,dw=dw,dk=12,ns=ns,shared=True); best=max(best,r[0]) if r[0]==r[0] else best
        if r[3] is None: break
        D={k:np.maximum(v,1e-3*np.median(v)) for k,v in r[3].items()}
    print(np.round(sg,3),'ns',ns,'margin %.5f'%best,flush=True)
