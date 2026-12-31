"""Full Hessian of the discrete K(V;h) in the complete basis of tent functions of M equal cells (evolution grid N=M*q+1), 5 values of V.
Smallest eigenvalues relative to Hess K2 (same scheme at h=0), and of Hess K in the L2 norm. Tests all directions the grid can carry."""
import sys;sys.path[:0]=['../pairing','../review_scan','../scan']
from jet import *
@nb.njit(parallel=True,cache=True)
def H_all(v,h,B,J):
    n=len(B);m=len(J);D=np.zeros((n,m));G=np.zeros((n,m));H=np.zeros((m,n,n))
    for i in nb.prange(n):
        c=run(v,h,B[i]);
        for q in range(m): D[i,q]=c[2,J[q]];G[i,q]=c[1,J[q]]
    for p in nb.prange(n*(n-1)//2):
        i=int((1+np.sqrt(1+8*p))/2)
        while i*(i-1)//2>p:i-=1
        while i*(i+1)//2<=p:i+=1
        j=p-i*(i-1)//2;c=run(v,h,B[i]+B[j])
        for q in range(m): x=c[2,J[q]]-D[i,q]-D[j,q];H[q,i,j]=x;H[q,j,i]=x
    for i in range(n):
        for q in range(m): H[q,i,i]=2*D[i,q]
    return H,G
def tents(M,q):
    x=np.linspace(0,1,M*q+1)*M;return np.array([np.clip(1-np.abs(x-i),0,None) for i in range(M+1)])
if __name__=='__main__':
    M,q=int(sys.argv[1]),int(sys.argv[2]);B=tents(M,q);N=M*q+1
    for k in EL.L():
        R,f=EL.L()[k];v=np.linspace(0,R,N);h=f(v+1e-300);th=EL.thr(v,h,1e-10);J=(np.array([.3,.5,.7,.85,1.])*(N-1)).astype(int)
        W,_=H_all(v,0*h,B,J)
        for x in (.5,.9,.99,.999):
            H,G=H_all(v,h*th*x,B,J);K0=dn.run(v,h*th*x)[2][J];o=[]
            for a in range(len(J)):
                m=int(np.ceil(J[a]/q))+1;w,U=sl.eigh(W[a][:m,:m]);T=U[:,1:]/np.sqrt(w[1:]);e,Z=sl.eigh(T.T@H[a][:m,:m]@T);z=T@Z[:,0]
                o.append('V%.2f K%.3g: %.4f (peak at %.2f) abs %.2e'%(v[J[a]],K0[a],e[0],B[np.argmax(np.abs(z))].argmax()/(N-1)*R,sl.eigvalsh(H[a][:m,:m])[0]))
            print(k,x,N,' | '.join(o),flush=True)
