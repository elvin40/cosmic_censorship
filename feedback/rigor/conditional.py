"""Newton-Kantorovich inequality with every constant rigorous except beta >= |U^-1| (inverse of the full linearized operator U(l,v)=v+O^-1(l a+A v) at the reference).
Norm: kappa_*=1, weights k1^m k2^n. Rigorous inputs: defect delta (exact integer arithmetic, exact.py), |O^-1|,|O^-1 DO| <= K2, |S Gamma_1| <= K1, |S Xi Gamma_2(v,w)| <= 3|v||w| (RT, Section 5, hand proofs).
Q(l,v)=O^-1(l(DO+S Gamma_1)v+S Xi Gamma_2(v,v)) has Lipschitz constant <= K2((1+K1)R+6R)=2cR on the ball |l|+|v|<=R. If h=4 beta^2 (K2 delta) c <1 (c=K2((1+K1)/2+3)) there is a unique zero with R<=2 beta K2 delta.
args: sol.pkl k1 k2 beta(finite section, floating point)"""
import sys,pickle
from exact import *
from refine import digits
d=pickle.load(open(sys.argv[1],'rb')); w,mi,e=d['w'],d['mu'],d['e']; k1,k2=Fr(sys.argv[2]),Fr(sys.argv[3]); b=Fr(sys.argv[4]); mu=Fr(mi,2**e)
N=w[0][0].shape[1]
for i,(R,I) in enumerate(w):                             # symmetry class: parity in m and n, reality at m=0, gauge
    M=R.shape[0]
    for X in (R,I): assert all(int(x)==0 for x in X[(1 if i<3 else 0)::2].ravel()) and (i or all(int(x)==0 for x in X[:,::2].ravel()))
    assert all(int(x)==0 for x in I[0])
g=abs(Fr(int(w[3][0][1,0]),2**e)); print('gauge Re w4_10 =',float(g),'(must be 0)'); assert g==0
r=residual(w,mi,e); dl=sum(upnorm(r,4*2**(2*e),k1,k2)); q=1/k2; K2=2/mu*(1+q)/(1-q); K1=4*q/(1-q*q); c=K2*((1+K1)/2+3); Y=K2*dl; bm2=1/(4*Y*c); f=lambda x:'%.3e'%float(x)
print(sys.argv[1],'norm',k1,k2,'\n RIGOROUS: delta',f(dl),'K1',f(K1),'K2',f(K2),'c',f(c),'Y',f(Y),'\n RIGOROUS: the argument closes if beta <= %.3e'%(float(bm2)**.5*(1-1e-9)))
h=4*b*b*Y*c; R=2*b*Y; P,m,a=digits(w,mi,e); print(' NOT RIGOROUS: beta =',f(b),'gives h =',f(h),'and radius R =',f(R)); K=P/2; pi=flint.arb.pi(); up2=flint.arb(0,float(R)*1.0000001); Kb=K+2*pi*up2; mb=m+up2; print(' reference values: 2K',P.str(30,radius=False),' <a>',a.str(30,radius=False)); print(' with this beta: 2K in',(2*Kb).str(25),' <a> in',(1-2*pi*mb/Kb).str(25),' e in',(Kb/(2*pi*mb)-1).str(25))
