"""Fixed-c statement fails: self-similar smooth interiors n=5, 6 have two real rates above C_E=(1+K)/2 (n=6: above 1)."""
from core import *
for K,cs in ((.8395110413,(.94,1.2)),(.8615061528,(1.002,1.2))):
    for d,Dl in ((.05,.25),(.03,.15)):
        b=make('css %.10f'%K,10.,d); v=V(b,0.,Dl)
        for c in cs: k=np.linalg.eigvals(v.square(v.mat(c))); k=k[np.argsort(-abs(k))][:4]; print('K=%.5f C_E=%.4f (1+K)/2=%.4f d=%.2f c=%.3f kappa %s real>1: %d'%(K,CE(b,2)[0],(1+K)/2,d,c,np.round(k,3),((k.real>1)&(abs(k.imag)<1e-8)).sum()),flush=True)
