"""Check core.py against refcode/ref.py + the direct formula D G[zeta]=2 int A e^A/int e^A, A from dM/(N r) on the ray."""
import sys;sys.path[:0]=['../refcode','../order2','../order_proof','../review_scan']
from core import *;import ref,red
def direct(N,R,f):
    v,vp=ref.lin(R,N);A,E,C,T,l,n=ref.go(v,vp,np.vstack([f(v)]*2),store=0);K=ref.Klog(E,vp[::2]);A=ref.go(v,vp,f(v),store=2)[0];o=[]
    for q in ((N-1)//8,(N-1)//4,(N-1)//2):
        j=2*q;c=np.arange(q+1);r=A[c,1,0,j][::-1].copy();M=2*A[c,3,0,j][::-1].copy();r[0]=M[0]=0;rr=np.where(r>0,r,1);w=1/((1-M/rr)*rr);w[0]=0
        a=np.r_[0,np.cumsum(np.diff(M)*(w[1:]+w[:-1])/2)];tz=lambda y:np.sum(np.diff(r)*(y[1:]+y[:-1])/2);e=np.exp(a);o.append((K[0,q],K[1,q]/2,tz(a*e)/tz(e)))
    return np.array(o).T
for nm in ('one','packet','core','lin'):
    f0=red.FAM[nm];v=np.linspace(0,3,401);s=thr(v,f0(v))
    for x in (.3,.9,.99):
        for N in (401,801):
            v=np.linspace(0,3,N);R=run(v,x*s*f0(v))[1];j=[(N-1)//4,(N-1)//2,N-1];d=direct(N,3.,lambda v:x*s*f0(v))
            print(nm,x,N,'K',R[0][j].round(5),d[0].round(5),'| kap/2',(R[1][j]/2).round(5),d[1].round(5),'| K+T',(R[0]+R[2])[j].round(5),d[2].round(5),flush=True)
