import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'../amplitude_cone')
from cert import *; from fractions import Fraction as F; from center_orders import it
dl=arb('0.0625')
for K in (F(11,20),F(7,10),F(19,20)):
    W,P=center(arb(K.numerator)/K.denominator,dl); A,B=it(K,30,90); d=F(1,16)
    w=sum(A[k]*d**k for k in range(31)); Y=sum(B[k]*d**k for k in range(31)); f=lambda z:arb(z.numerator)/z.denominator
    print(float(K),'author W',W,'P',P,'| contains the 30-term series value (tail <1e-25):',W.contains(f(w)),P.contains(1/f(Y)),'| actual error/radius w %.1f P %.1f'%(abs(float((W.mid()-f(w)).mid()))/float(W.rad()),abs(float((P.mid()-1/f(Y)).mid()))/float(P.rad())),'last terms %.0e'%float(A[30]*d**30))
