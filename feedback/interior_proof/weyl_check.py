"""NUMERICAL cross-check of the formula in weyl.py: 3w against 1+R^2(d_X^2-d_T^2)log R by finite differences (independent of the field equations for m and phi)."""
import os,sys
sys.dont_write_bytecode=True; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../rigor')
import numpy as np
from rt import load_refa
mu,C=load_refa(H+'/../rigor/ref/RefA.dat'); M,N=C[1].shape; W=np.outer(np.where(np.arange(M)==0,1,2),np.where(np.arange(N)==0,1,2))
def ev(c,t,x): return ((np.exp(.5j*np.outer(t,np.arange(M)))@(c*W))*np.cos(np.outer(np.arange(N),np.arccos(x))).T).sum(1).real
def logR(T,X):
    xi=-X/T; tau=-np.log(-T)/mu; return np.log(mu*X/(mu+xi*(ev(C[0],tau,xi)-ev(C[1],tau,xi)+ev(C[1],tau,-xi))/2))
r=np.random.default_rng(1); xi=r.uniform(.3,.97,60); tau=r.uniform(0,2*np.pi,60); T=-np.exp(-mu*tau); X=-xi*T; k=2.5e-3; L=logR(T,X)
A=1+np.exp(2*L)*(logR(T,X+k)+logR(T,X-k)-logR(T+k,X)-logR(T-k,X))/k**2
w1,w2,B,w4,G=ev(C[0],tau,xi),ev(C[1],tau,xi),-ev(C[1],tau,-xi),ev(C[3],tau,xi),-ev(C[3],tau,-xi); q=mu+xi*(w1-w2-B)/2
w=1-(mu-xi*B)*(mu-xi*w2)/q**2+xi**2*G*w4/q**2/3
print('max |3w - finite difference| = %.1e ; 3w in [%.3f, %.3f]'%(abs(3*w-A).max(),3*w.min(),3*w.max())); assert abs(3*w-A).max()<1e-3
