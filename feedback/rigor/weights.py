"""Choice of k2 and of the field weights (floating point, a design step only): number of columns with one-step norm > .95."""
import sys; sys.argv=['x','data/sol2_160x200.npz','64','90','1.005']
from perron import *
import pickle,os
from scipy.interpolate import RegularGridInterpolator as I
from scipy.optimize import minimize
ms=(0,12,24,48,80,120,180); ns=(0,20,40,80,140,200,300,420,600); m,n=np.mgrid[0:180,0:600]; pt=np.c_[m.ravel(),n.ravel()]
for k2 in (1.1,1.15,1.2):
    f='data/w_%.2f.pkl'%k2
    if not os.path.exists(f): pickle.dump(np.array([[mat(mu,C,a,b,k1,k2) for b in ns] for a in ms]),open(f,'wb'))
    R=pickle.load(open(f,'rb')); T=[[I((ms,ns),R[...,i,j])(pt) if R[...,i,j].any() else 0 for j in range(4)] for i in range(4)]; fac=[.5,1,1,1]  # field 1: odd n only
    def cnt(l,soft=True): g=np.exp(np.r_[0,l]); c=[sum(g[i]*T[i][j] for i in range(4))/g[j] for j in range(4)]; return sum(q*(1/(1+np.exp(-(x-.95)/.03))).sum() if soft else q*(x>.95).sum() for q,x in zip(fac,c))
    b=min((minimize(cnt,x0,method='Nelder-Mead',options=dict(maxiter=400)) for x0 in ([1.2,-1.5,-.3],[.7,-1,0])),key=lambda q:q.fun); print(k2,'weights',np.round(np.exp(np.r_[0,b.x]),3),'real columns',int(cnt(b.x,False)),flush=True)   # m of one parity, two phases: factor 1 per (m,n)
