"""Exact Hankel minors of m_k=k!c_{k+1} at arrival (1,1) and on a rational grid of labels, polynomial data. Reports first nonpositive minor if any; normalized size-2 ratio m0m2/m1^2 (float)."""
from exactser import *;import time
v=Y+X
def T(n):
    a,b=ONE,2*v-1
    for _ in range(n-1): a,b=b,2*(2*v-1)*b-a
    return b
D={'v':(v,14),'v^2':(v**2,12),'v^3':(v**3,12),'v^8':(v**8,8),'1-(1-v)^3':(1-(1-v)**3,12),'1-(1-v)^6':(1-(1-v)**6,8),'1-(1-v)^12':(1-(1-v)**12,6),'T3(2v-1)':(T(3),12),'T5(2v-1)':(T(5),9),'T8(2v-1)':(T(8),7),'v-3v^2':(v-3*v**2,12),'v^2-2v^3':(v**2-2*v**3,12),'v^2(1-v)^2':(v**2*(1-v)**2,9),'v^6(1-v)^2':(v**6*(1-v)**2,7)}
if __name__=='__main__':
    for nm,(h,n) in D.items():
        t=time.time();c=coeffs(h,n);a=ev(c,1,1);o=minors(a);bad=[(sh,d+1) for sh in (0,1) for d,q in enumerate(o[sh]) if q<=0];worst=[];G=16
        for i in range(1,G):
            for j in range(i+1,G+1):
                w=ev(c,fmpq(i,G),fmpq(j,G));p=minors(w);b=[(sh,d+1) for sh in (0,1) for d,q in enumerate(p[sh]) if q<=0]
                if b: worst.append((i,j,b[0]))
        print('%-12s n=%d sizes %d,%d arrival nonpositive minors: %s | labels %d violations: %s | c1c3/c2^2 arrival %.4f, %.1fs'%(nm,n,len(o[0]),len(o[1]),bad or 'none',G*(G-1)//2,worst[:4] or 'none',float((a[0]*a[2]/a[1]**2).p)/float((a[0]*a[2]/a[1]**2).q),time.time()-t),flush=True)
