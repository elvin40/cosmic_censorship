from exact import *; from coneN import Cone; import json
for j in (2,3,4):
    best=None
    for n in (12,16):
        for al in (.8,1.,1.3,1.7,2.2,3.,4.):
            for ex in (1.1,1.18):
                S=Solver(n); c,par=setup(S,'j',j,al,ex)
                if c is None or al*par[1]**2>.95: continue
                m=S.fine(c)
                if best is None or m<best[0]: best=(m,S,c,par,n)
        if best is None: print('g',j,n,'no containing ellipsoid',flush=True); continue
        m,S,c,par,nn=best; r=Cone(S,c,deg=24,nt=81).report(); s=summary(S,c)
        print('g',j,nn,'par',np.round(par,3),'Ric %.1e'%m,'psi %.5f'%s['psi'],{k:(np.round(v,5) if not isinstance(v,float) or v>1e-3 else '%.1e'%v) for k,v in r.items() if k!='sig'},flush=True)
        np.save(f'exact_j_{j}.npy',c)
