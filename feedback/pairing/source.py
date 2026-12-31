"""Second sigma-derivatives (sigma=s^2) at fixed labels (y,v), from full fields at sigma(1-d),sigma,sigma(1+d): X'' sigma^2 for A=log g, log gbar, M=(g-gbar)/r, K_y=e^{-Kc}M, K. Prints minimum, position, and scale max|X''|. Tests whether (K_y)'' >= 0 (transport equation for K'' with signed source)."""
import pair,sigma as SG,ev_lines as EL,numpy as np,sys
from multiprocessing import get_context
def job(a):
    k,x,N=a;v=SG.grid(k,N);h=SG.data(k,v);s0=EL.thr(v,h,1e-9);d=.004 if x<.9 else .04*(1-x);F=[]
    for q in (1-d,1.,1+d):
        A,m=pair.evo(v,h*s0*(x*q)**.5)
        if m>.9999: return '%s failed'%k
        r=A[0];g=np.exp(A[2]);gb=np.exp(A[3]);M=np.zeros_like(r);u=np.triu(np.ones_like(r),2)>0;M[u]=(g[u]-gb[u])/r[u];F.append(dict(A=A[2],logGbar=A[3],M=M,Ky=np.exp(-np.diag(A[4]))[:,None]*M,K=A[4]))
    o=[]
    for c in F[0]:
        z=np.where(u,(F[2][c]-2*F[1][c]+F[0][c])/d**2,0);z1=np.where(u,(F[2][c]-F[0][c])/(2*d),0);i=np.unravel_index(np.argmin(z),z.shape);o.append("%s'' min %.3g at (%.2f,%.2f) max %.3g, %s' min %.2g"%(c,z[i],v[i[0]],v[i[1]],z.max(),c,z1.min()))
    # K'' = int (Ky)'' dy on the ray with the most negative share
    z=np.where(u,(F[2]['Ky']-2*F[1]['Ky']+F[0]['Ky'])/d**2,0);n=np.where(z<0,-z,0).sum(0)/np.abs(z).sum(0).clip(1e-300);j=np.argmax(n[N//10:])+N//10
    return '%s sigma/s*^2 %g N %d: '%(k,x,N)+' | '.join(o)+' | largest negative share of int |Ky\'\'|dy: %.3f at V=%.2f'%(n[j],v[j])
if __name__=='__main__':
    with get_context('fork').Pool(4) as P:
        for r in P.imap(job,[(k,x,N) for k in ('control','pair','rand1','rand3','dbl2_-0.001') for x in (.05,.5,.95) for N in (400,800)]): print(r,flush=True)
