"""Weak limit. Prediction (SIGN_D.md): the nonzero eigenvalues of V_z, z=e^{lam H}, tend to kappa_k=2<a>/(lam+2 pi i k/H). Long domain X needed (tail length ~ 1/<a>)."""
from core import *; from volt import kap
for nm,X,d in (('path 0.15',130.,.13),('path 0.15',130.,.1),('path 0.2',90.,.1),('path 0.2',90.,.07),('path 0.3',50.,.07),('path 0.3',50.,.05),('path 0.4',40.,.05)):
    b=make(nm,X,d); a=b.amean(); S=setup(b,.8*a/(1-a)); P=b.map(.8*a/(1-a),(1.,))[0]; r=np.log(np.sort(abs(np.linalg.eigvals(P)))[::-1][:2])/b.H
    for f in (1.3,1.6,1.9):
        l=f*a; k=kap(S,np.exp(l*b.H),5); pr=[2*a/(l+2j*np.pi*j/b.H) for j in (0,1,2)]; k=k[np.argsort(-abs(k))]
        print(nm,X,d,'<a>=%.4f r1/<a>=%.3f r2/<a>=%.3f lam=%.1f<a>'%(a,r[0]/a,r[1]/a,f),'kappa',np.round(k,4),'pred',np.round(pr,4),'(k0-1)/pred',flush=True)
