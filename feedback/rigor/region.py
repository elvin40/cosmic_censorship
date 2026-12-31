"""Map of the best column norms over (m0,n0), field weights g optimized at one point and then fixed. args: sol M N k1 k2 m-list n-list"""
import sys; av=sys.argv; sys.argv=av[:5]
from perron import *
k1,k2=float(av[4]),float(av[5]); ms=eval(av[6]); ns=eval(av[7]); R={(m,n):mat(mu,C,m,n,k1,k2) for m in ms for n in ns}
from scipy.optimize import minimize
f=lambda g,X:(np.exp(g)@X/np.exp(g)).max()                # weighted column norm : sum_d' g_d' R_{d'd}/g_d
def tot(g): v=np.array([f(np.r_[0,g],X) for X in R.values()]); return np.maximum(v-.6,0).sum()+.01*v.max()
b=min((minimize(tot,x0,method='Nelder-Mead',options=dict(maxiter=4000)) for x0 in ([0,0,0],[2,-1,1],[2,0,2],[3,0,2])),key=lambda q:q.fun); g=np.r_[0,b.x]; print('SOL',av[1],'k1',k1,'k2',k2,'field weights',np.round(np.exp(g),3)); print('  m\\n ',*('%6d'%n for n in ns))
for m in ms: print('  %4d'%m,*('%6.3f'%f(g,R[m,n]) for n in ns),flush=True)
