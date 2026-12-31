"""Signs of the terms in kappa=a+b+c (PAIRING.md 5.2) on every ray V>=R/10 with kappa from central differences. signs.csv: line,s/s*,N, min and max over rays of T1/kap,T2/kap,a/kap,b/kap,c/kap, negative share of phi_t psi_t."""
from pair import *
import ev_lines as EL,csv
from multiprocessing import get_context
def terms(b,p,m,e,j):
    v=b.v[:j+1];r,ph,lg,lb,K,_=b.A[:,:j+1,j];V=r[0];rd,pd=[(p.A[k,:j+1,j]-m.A[k,:j+1,j])/(2*e) for k in (0,1)];ry=-np.exp(lb-b.Kc[:j+1]);pr=D(ph,v)/ry;psi=pd-pr*rd;pst=D(psi,v)/ry
    I=lambda F:-trap(F,r);r0=b.A[0,0,:j+1];f0=b.A[1,0,:j+1];th=b.A[5,0,:j+1]-f0;c=f0[-1];L=lambda q:q.A[3,0,j]-q.A[2,0,j]
    T1=2*I(r*pr*pst);T2=(L(p)-L(m))/(2*e);A=2*I(r*pr*pst*(1-r*r/V**2));B=-2/V**2*I(r*r*pr*(psi-c));C=-2/V**2*trap(r0*(th**2-(f0-c)**2),r0)
    q=pr*pst*r;neg=I(np.maximum(-q,0))/I(np.abs(q));n2=0.
    return (p.Kc[j]-m.Kc[j])/(2*e),T1,T2,A,B,C,neg,rd.max()/V,(r*pr*(psi-c)).max(),(r*pr*(psi-c)).min()
def job(a):
    k,x,N=a;R,f=EL.L()[k];v=np.linspace(0,R,N+1);h=f(v+1e-300);s=EL.thr(v,h)*x;e=1e-3 if x<.95 else (1-x)/20
    b,p,m=[S(v,s*h*q) for q in (1,1+e,1-e)];J=range(N//10,N+1,N//100);X=np.array([terms(b,p,m,e,j) for j in J]);X=X[X[:,0]>1e-5*1];k0=X[:,:1];Z=X[:,1:6]/k0;i=np.argmax(X[:,6])
    return [k,x,N]+['%.4g'%y for y in (X[:,0].min(),X[:,0].max(),np.abs(X[:,1]+X[:,2]-X[:,0]).max()/X[:,0].max(),np.abs(X[:,3:6].sum(1)-X[:,0]).max()/X[:,0].max())]+['%.3g'%y for q in range(5) for y in (Z[:,q].min(),Z[:,q].max())]+['%.3f'%X[:,6].max(),'%.4f'%v[list(J)[-len(X)+i]],'%.2g'%X[:,7].max()]
if __name__=='__main__':
    H='line,x,N,kapmin,kapmax,errT,errabc,T1min,T1max,T2min,T2max,amin,amax,bmin,bmax,cmin,cmax,negshare,V_at,rdot_max'.split(',')
    with get_context('fork').Pool(4) as P,open('signs.csv','w',newline='') as fh:
        w=csv.writer(fh);w.writerow(H);print(*H)
        for q in P.imap(job,[(k,x,N) for N in (400,800) for k in EL.L() for x in (.3,.8,.95,.99)]): w.writerow(q);fh.flush();print(*q,flush=True)
