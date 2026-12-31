"""3x3 Schur complement (order 5) on exact data: sign of its y-derivative, random polynomials of degree 4..6 with core weight"""
from ex2 import *;import time
R=random.Random(7);b=2*(Y+X)-1;P=[ctx.constant(1),b];t0=time.time();nd=n5=n3=0;w=(9,)
for _ in range(5):P.append(2*b*P[-1]-P[-2])
L=[(fmpq(i,20),fmpq(1)) for i in range(1,20)]
while time.time()-t0<100:
    co=[R.randint(-9,9) for _ in range(R.randint(4,6))];h=sum((q*P[k+1] for k,q in enumerate(co)),ctx.constant(0));c=coeffs(h,5);D=[dv(p) for p in c];nd+=1;a=b_=0
    for y,v in L:
        q=tests([E(p,y,v) for p in c],[E(p,y,v) for p in D])
        if q and q.get('S5',9)<0:
            a=1
            if q['S5']<w[0]: w=(q['S5'],float(y),co)
        if q and q['S3']<0:b_=1
    n5+=a;n3+=b_
print('data',nd,'S5 decreasing somewhere:',n5,'S3 decreasing somewhere:',n3,'worst S5 (Chebyshev coefficients)',w)
