"""Random polynomial data (degree 3..6, small rational coefficients), exact minors at labels v=1 (dilation), y from 1/1000 to 999/1000."""
from exacthank import *;import random
sd=int(sys.argv[1]);T_=float(sys.argv[2]);R=random.Random(sd);t=time.time();cnt=lab=0;bad=[];mn={}
ys=[fmpq(1,1000),fmpq(1,100),fmpq(1,20),fmpq(1,8),fmpq(1,4),fmpq(2,5),fmpq(1,2),fmpq(3,5),fmpq(3,4),fmpq(7,8),fmpq(19,20),fmpq(99,100),fmpq(999,1000),fmpq(1)]
f=lambda q:float(q.p)/float(q.q) if abs(q.p)<10**300 and q.q<10**300 else int(q.p*10**40//q.q)/1e40
while time.time()-t<T_:
    d=R.choice((3,3,4,5,6));n={3:10,4:8,5:7,6:6}[d];u=2*v-1;P=[ONE,u]
    for _ in range(d-1): P.append(2*u*P[-1]-P[-2])
    h=sum((R.randint(-9,9)*R.choice((0,1,1))*p for p in P[1:]),Z)
    if h==0: continue
    c=coeffs(h,n);cnt+=1
    for y in ys:
        w=ev(c,y,1);lab+=1
        if any(q<=0 for q in w): bad.append(('c',str(h),str(y)))
        o=minors(w);m=[fact(k)*q for k,q in enumerate(w)]
        for sh in (0,1):
            for i,q in enumerate(o[sh]):
                if q<=0: bad.append((sh,i+1,str(h),str(y)))
                if i:
                    dg=fmpq(1)
                    for k in range(i+1): dg*=m[2*k+sh]
                    z=f(q/dg);key=(sh,i+1)
                    if key not in mn or z<mn[key][0]: mn[key]=(z,str(y),n)
print('seed',sd,'data',cnt,'labels',lab,'violations',len(bad),bad[:3]);print({k:('%.2e'%z[0],z[1]) for k,z in sorted(mn.items())},flush=True)
