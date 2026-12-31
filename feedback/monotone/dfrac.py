"""share of random exact data with a y-derivative (R3,S3,c2) or a value (c2, Q=c1c3-c2^2/2) negative somewhere, per dimension"""
import sys;sys.argv=[sys.argv[0],'5','']
from qmin import *;import random
R=random.Random(5);P=[[R.randint(-9,9) for _ in range(R.randint(2,5))] for _ in range(60)];ys=[fmpq(i,20) for i in range(1,20)]
for D in (4,6,8,12,16,18,20):
    n=dict(R3=0,S3=0,c2=0,c2neg=0,Qneg=0,c1=0)
    for t in P:
        w=cheb[:len(t),:len(t)]; pol=[fmpq(int(round(q))) for q in np.array(t)@w]
        if not any(pol): continue
        c=dcoeffs(p0(pol),3,D);d=[dv(q) for q in c];B=set()
        for y in ys:
            a=[E(q,y,1) for q in c];e=[E(q,y,1) for q in d]
            if e[0]<0:B.add('c1')
            if e[1]<0:B.add('c2')
            if a[1]<=0:B.add('c2neg')
            if 2*a[0]*a[2]<a[1]**2:B.add('Qneg')
            if e[0]*a[2]*a[1]+a[0]*e[2]*a[1]-2*a[0]*a[2]*e[1]<0:B.add('R3')
            if e[2]-a[1]*e[1]/a[0]+a[1]**2*e[0]/(2*a[0]**2)<0:B.add('S3')
        for k in B:n[k]+=1
    print('D',D,'of 60 random data, violation somewhere:',n,flush=True)
