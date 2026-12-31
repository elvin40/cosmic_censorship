"""tests at one label: cone rate form G=c1'c3'-c2'^2/2 (normalized by c2'^2+c1'c3'), S3,S4, 3x3 Schur complement S5 (derivatives in y at fixed v). Normalization: all numbers scale free"""
from ex import *
import random
def schur(m,d):
    """derivative and value of the last Schur complement of the Hankel matrix (m_{i+j}); derivative=int p^2 dmu' with p orthogonal"""
    n=(len(m)+1)//2
    from flint import fmpq_mat
    if n==1: return m[0],d[0]
    A=fmpq_mat(n-1,n-1,[m[i+j] for i in range(n-1) for j in range(n-1)]);b=fmpq_mat(n-1,1,[-m[i+n-1] for i in range(n-1)])
    if A.det()==0: return None
    x=[A.solve(b)[i,0] for i in range(n-1)]+[fmpq(1)]
    f=lambda q:sum((x[i]*x[j]*q[i+j] for i in range(n) for j in range(n)),fmpq(0));return f(m),f(d)
F=[1,1,2,6,24,120,720]
def tests(c,d):
    """c,d lists c_1.., c_1'.."""
    m=[F[k]*q for k,q in enumerate(c)];p=[F[k]*q for k,q in enumerate(d)];o={}
    if p[0]<=0: return None
    o['c1cone']=float(p[0])
    if m[0]>0: o['W4']=float(m[1]/m[0]**2)
    G=p[0]*p[2]-p[1]**2;o['cone2']=float(G/(p[1]**2+abs(p[0]*p[2]))) if p[1]!=0 else 1.
    if m[0]>0:
        o['mean']=float(p[1]/p[0]/abs(m[1]/m[0])) if m[1]!=0 else 9.
        s,t=schur(m[:3],p[:3]);o['S3']=float(t/(p[2]+0) if p[2]>0 else t);o['S3val']=float(s/m[2]) if m[2]!=0 else 9.
        o['R3']=float(p[0]/m[0]+p[2]/m[2]-2*p[1]/m[1]) if m[1]*m[2]!=0 else 9.
        if len(m)>3:
            x=m[1]/m[0];t=p[3]-3*x*x*p[1]+2*x**3*p[0];o['S4']=float(t/abs(p[3])) if p[3]!=0 else 9.;o['c4p']=float(p[3]/p[0])
        if len(m)>4:
            q=schur(m[:5],p[:5])
            if q: o['S5']=float(q[1]/abs(p[4])) if p[4]!=0 else 9.
            H=fmpq_mat(3,3,[p[i+j] for i in range(3) for j in range(3)]);o['cone3']=float(H.det()/abs(p[0]*p[2]*p[4])) if p[2]*p[4]!=0 else 9.
    return o
from flint import fmpq_mat
def scan2(h,labels,n):
    c=coeffs(h,n);D=[dv(p) for p in c];b={}
    for y,v in labels:
        q=tests([E(p,y,v) for p in c],[E(p,y,v) for p in D])
        if q:
            for k,a in q.items():
                if k not in b or a<b[k][0]: b[k]=(a,float(y),float(v))
    return b
sh2=lambda nm,b:print(nm,' '.join('%s:%+.3g@%.3g,%.3g'%(k,*q) for k,q in b.items()),flush=True)
LB=[(fmpq(i,20)*fmpq(v,5),fmpq(v,5)) for v in range(1,6) for i in range(1,20)]+[(fmpq(k,1000),fmpq(1)) for k in (1,3,10,25,960,980,990)]
if __name__=='__main__':
    v=Y+X
    for nm,h,n in [('v',v,5),('v^3',v**3,5),('1-(1-v)^6',1-(1-v)**6,5),('v+3(1-v)^8',v+3*(1-v)**8,4),('v+10(1-v)^12',v+10*(1-v)**12,4),('v-10(1-v)^12',v-10*(1-v)**12,4),('T5',16*(2*v-1)**5-20*(2*v-1)**3+5*(2*v-1),5)]:
        sh2(nm,scan2(h,LB,n))
    rng=random.Random(1);w={}
    for t in range(40):
        d=rng.randint(2,6);b=2*v-1;h=sum((rng.randint(-9,9)*b**k for k in range(d+1)),ctx.constant(0))
        if h.total_degree()<1: continue
        for k,q in scan2(h,LB,5 if d<5 else 4).items():
            if k not in w or q[0]<w[k][0]: w[k]=(*q[:3],);
    sh2('40 random',w)
