"""Test of gamma'(0) = 2(1+K) lam0^(kappa+1) dc/dK at the smooth interiors, and parity of the mode count."""
import json,numpy as np
from evans import gamma,params,interior,match
Z=json.load(open('../counting/smooth_zeros.json'))
def cof(K,l1,M=22.):
    w1,p1,_,_=interior(K,[1.],l1,8000); return match(K,w1,p1,M)[1]
print('n K kappa | gamma\'(0) | 2(1+K)lam0^(k+1) c\'(K) | ratio | c(K_n)')
for n in range(5):
    K=float(Z[str(n)]);q,ka=params(K)
    for l1,M in ((4.,20.),(5.,24.)):
        G,c,l0,res=gamma(K,[1e-4,-1e-4],l1,M,8000,smooth=True); g1=(G[0]-G[1])/2e-4
        h=1e-4; cp=(cof(K+h,l1,M)-cof(K-h,l1,M))/(2*h)
        r=2*(1+K)*l0**(ka+1)*cp
        print(n,'%.8f %.4f'%(K,ka),'| %.6f | %.6f | %.7f | %.1e (l1=%g)'%(g1,r,g1/r,cof(K,l1,M),l1),'mismatch %.1e'%res,flush=True)
