"""Solution 2: constraint operator at the TRUE solution. args: R (radius from nk.py) Zs Bs (constraint columns in the norm of cfg)  cfg"""
import sys,json,numpy as np,common
from common import Norm
common.SHARP=True; R,Z,B=map(float,sys.argv[1:4]); c=json.load(open(sys.argv[4])); N=Norm(c['k1'],c['k2'],c['g']); mu=float(np.load(c['ref'])['mu']); cm=0
for k in range(4): w=np.zeros((4,1,1)); w[k]=1; cm=max(cm,N.mult(w))
b=(N.K2(mu)*cm*R/.3+R*N.K2(mu)*(1+N.gam()))*(1+1e-9); be=B/(1-Z)*(1+1e-9); print('constraint operator: beta %.5g, change %.3e, product %.3e'%(be,b,be*b),'-> invertible at the true solution' if Z<1 and be*b<1 else 'NOT CLOSED')
