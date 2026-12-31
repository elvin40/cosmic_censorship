"""Floating point: constraint defects (Omega_2sharp^+, even part of Omega_1^+) and RT's conditions 2Dpre (b),(d) for a reference; exponents of growth of |U^-1|. args: sol"""
import sys
from rt import *
from spec import load
mu,C=load(sys.argv[1]); s=RT(*C.shape[1:]); P=lambda z:z[...,::-1]; f=s.grid(C); a,b,c,d=f; B,Cc,D=-P(b),-P(c),-P(d); xi=np.cos(np.pi*np.arange(s.Gx+1)/s.Gx)
Oc=lambda i,X:s.grid((.5j*s.m*X+mu*DA(X))[None])[0]
o2=xi*Oc(1,-par(C[1]))+mu*(2*B-2*Cc)+xi/4*(-4*B*B+8*Cc*B-4*D*D)
o1=xi*Oc(0,C[0])+2*mu*a+xi/4*(a*a-2*b*a-6*B*a+4*Cc*a+b*b-2*B*b-4*Cc*b+B*B+4*Cc*B-4*D*D)
print(sys.argv[1],'max |Omega_1^+| %.2e  |Omega_2sharp^+| %.2e'%(abs(o1).max(),abs(o2).max()),' min 2mu+xi(w1-w2+Pw2) on [-1,1]: %.4f'%(2*mu+xi*(a-b+P(b))).min(),' |w4|max %.3f'%abs(d).max(),'m=1 coefficient of w4 %.3f'%abs(C[3,1]).max())
