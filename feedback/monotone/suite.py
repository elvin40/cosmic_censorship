"""random exact suite: fraction of data and labels with a negative y-derivative, three descriptions (fixed v, fixed x, coefficients at fixed area radius r on the ray v), and the smallest logarithmic derivative x S'/S, y S'/S"""
from ex2 import *
from exactser import M,mulx
import sys,time
def atr(c):
    r1,r2=-mulx(M(c[0])),-mulx(M(c[1]));y1=r1;y2=r2+dv(r1)*y1;d1=dv(c[0])
    return [c[0],c[1]+d1*y1,c[2]+dv(c[1])*y1+d1*y2+dv(d1)*y1**2/2]
def q3(a,d):
    c1,c2,c3=a;p,q,r=d;z={}
    z['c1']=p;z['c2']=q;z['c3']=r;z['c2/c1']=q*c1-p*c2;z['c2/c1^2']=q*c1-2*p*c2
    if c2!=0: z['R3']=((p*c3+c1*r)*c2-2*c1*c3*q)*(1 if c2>0 else -1)
    z['Q']=p*c3+c1*r-c2*q;z['S3']=r-c2*q/c1+c2**2*p/(2*c1**2);return z
if __name__=='__main__':
    R=random.Random(int(sys.argv[1]));T=float(sys.argv[2]);t0=time.time();neg={};tot={};dat={};nd=0;lo={};b=2*(Y+X)-1
    P=[ONE_:=ctx.constant(1),b]
    for _ in range(5):P.append(2*b*P[-1]-P[-2])
    lab=[(fmpq(i,20),fmpq(1)) for i in range(1,20)]+[(fmpq(1,1000),fmpq(1)),(fmpq(99,100),fmpq(1)),(fmpq(999,1000),fmpq(1))]
    while time.time()-t0<T:
        d=R.randint(2,6);h=sum((R.randint(-9,9)*P[k] for k in range(1,d+1)),ctx.constant(0))
        if h==0: continue
        c=coeffs(h,3);nd+=1
        for nm,cc,der in (('v',c,dv),('x',c,dx),('r',atr(c),dv)):
            D=[der(p) for p in cc];bad=set()
            for y,v in lab:
                a=[E(p,y,v) for p in cc];e=[E(p,y,v) for p in D];z=q3(a,e)
                for k,q in z.items():
                    tot[nm,k]=tot.get((nm,k),0)+1
                    if q<0: neg[nm,k]=neg.get((nm,k),0)+1;bad.add(k)
                if nm!='x':
                    S=a[2]-a[1]**2/(2*a[0]);
                    for kk,q in (('xS\'/S',(1-y)*z['S3']/S),('yS\'/S',y*z['S3']/S),('R3',a[0]*a[2]/a[1]**2 if a[1]!=0 else fmpq(9))):
                        q=float(q)
                        if (nm,kk) not in lo or q<lo[nm,kk][0]: lo[nm,kk]=(q,float(y),str(h))
            for k in bad: dat[nm,k]=dat.get((nm,k),0)+1
    print('data',nd)
    for k in tot: print(k,'labels negative %d of %d, data %d of %d'%(neg.get(k,0),tot[k],dat.get(k,0),nd))
    for k,q in lo.items(): print(k,q)
