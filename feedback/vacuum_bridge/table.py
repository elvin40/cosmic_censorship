"""w_ess(k)=d-(k-1/2)(1-kap), d=(D-2)/2; order k above which a mode of rate lam lies above w_ess."""
import numpy as np
def row(n,kap,lams,D=4):
    d=(D-2)/2; print(f'{n:26s} kap={kap:.4f} w_ess(1)={d-.5*(1-kap):.4f} w_ess=0 at k={.5+d/(1-kap):.3f}  modes',[(round(l,4),'k>%.3f'%(.5+(d-l)/(1-kap))) for l in lams])
row('Kasner (-1,2,2)/3',2/3,[2/3,1/3,1/3])
for u in (2,3): row(f'Kasner u={u}',(u+u*u)/(1+u+u*u),[2*u/(1+u+u*u)])
for e,c in ((2,.5),(2,.7),(5,.5),(5,.8),(1,.5)):
    R=np.sqrt((.25+e*e)**2-c*c*(1+e*e)); k=2*np.sqrt((R+.25-e*e)/2); row(f'F({e},{c}) k={k:.5f}',1/3+2/(3*(1+k)),[2/3,(1-k)/3])
row('scalar Kasner (7,1,1)/9',7/9,[-2/9]); row('vacuum D=5 (-1,1,1,1)/2',1/2,[.5],5)
row('vacuum D=50',1/7,[-4/7],50)
