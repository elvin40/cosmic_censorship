"""Convergence of the unweighted form of BARRIER.md 4.2 under refinement near the center (knot spacing Dl, grid d)."""
from norms import *
for nm in ('path 1','path 0.8','css 0.57613','css 0.3333333333'):
    for d,Dl in ((.05,.2),(.05,.13),(.025,.13),(.025,.065),(.0125,.065),(.0125,.035)):
        w=N2(make(nm,8.,d),Dl,8,7.).S(np.zeros(9)); print(nm,'d=%.4f Dl=%.3f largest three %s half sum %.3f'%(d,Dl,np.round(w,3),(w[0]+w[1])/2),flush=True)
