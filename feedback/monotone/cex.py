"""exact counterexamples. (1) R3,R4 decreasing in y. (2) S3=c3-c2^2/(2c1) decreasing in y (degree 4), interior labels. (3) nothing else"""
from ex2 import *
v=Y+X
def line(nm,h,ys,V=1,n=4):
    c=coeffs(h,n);D=[dv(p) for p in c];print(nm,'v=%s'%V)
    for y in ys:
        a=[E(p,y,V) for p in c];d=[E(p,y,V) for p in D];q=quant(a,d);y_=fmpq(y);xx=float(fmpq(V)-y_)
        print('  y=%-8s'%y_,'  '.join('%s=%.6g d=%+.3g'%(k,float(q[k][0]),float(q[k][1])) for k in ('c2/c1^2','R3','R4','S=c3-c2^2/2c1')),' x S\'/S=%+.4f sign(dR3,dR4,dS)=%s'%(xx*float(q['S=c3-c2^2/2c1'][1]/q['S=c3-c2^2/2c1'][0]),[(q[k][1]>0)-(q[k][1]<0) for k in ('R3','R4','S=c3-c2^2/2c1')]),flush=True)
    return c
fr=lambda *a:[fmpq(i,100) for i in a]
line('h=v+10(1-v)^12',v+10*(1-v)**12,fr(1,5,10,20,30,35,40,45,49),fmpq(1,2))
line('h=v+30(1-v)^12',v+30*(1-v)**12,fr(1,5,10,20,30,40,50,60,70,80,90,99))
for w in ((-51491,-262166,781235,-444445),(-515,-2622,7812,-4444),(-5,-26,78,-44)):
    line('coef v..v^4 = %s'%(w,),sum((q*v**(k+1) for k,q in enumerate(w)),ctx.constant(0)),fr(50,70,80,90,95,98,99)+[fmpq(999,1000)])
