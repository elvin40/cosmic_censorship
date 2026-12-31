"""Taylor series of the discrete Bondi scheme (review_scan/dn.py) in one parameter x, to order M-1.
run(v,H,sh,top): H[:,n] = coefficients of h on the first cone. sh=1: h = sqrt(x)*H, so theta^2 = x*Theta^2 (expansion at zero amplitude, x = sigma). sh=0: ordinary expansion.
Returns C[j,:] = coefficients of K at the arrival of ray j (j<=top), and K on the last computed cone. Works for complex H.
main: check against finite evaluation of the original scheme."""
import sys,os,numpy as np,numba as nb
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pairing',os.path.dirname(os.path.abspath(__file__))+'/../review_scan']
O=dict(inline='always',error_model='numpy')
@nb.njit(error_model='numpy')
def mul(a,b,c):
    M=len(a)
    for n in range(M):
        s=a[0]*b[n]
        for k in range(1,n+1): s+=a[k]*b[n-k]
        c[n]=s
@nb.njit(error_model='numpy')
def ex(a,c):
    M=len(a);c[0]=np.exp(a[0])
    for n in range(1,M):
        s=0*c[0]
        for k in range(1,n+1): s+=k*a[k]*c[n-k]
        c[n]=s/n
@nb.njit(error_model='numpy')
def inv(a,c):
    M=len(a);i=1/a[0];c[0]=i
    for n in range(1,M):
        s=0*i
        for k in range(1,n+1): s+=a[k]*c[n-k]
        c[n]=-s*i
@nb.njit(error_model='numpy')
def rhs(v,h,K,i,N,kd,F,sh):
    M=h.shape[1];Z=lambda:np.zeros(M,h.dtype)
    ec=Z();l=Z();lp=Z();dr=Z();r=Z();I=Z();L=Z();Q=Z();qp=Z();tg=Z();ri=Z();t=Z();t2=Z();q=Z();g=Z();gt=Z();w=Z();r2=Z();k=Z();f=Z()
    ex(-K[i],ec);lp[:]=ec;kd[i]=0;F[i]=0
    for j in range(i+1,N):
        d=v[j]-v[j-1];ex(-K[j],l)
        for n in range(M): dr[n]=(l[n]+lp[n])*d/2;r[n]+=dr[n];w[n]=(h[j,n]+h[j-1,n])/2
        mul(dr,w,f)
        for n in range(M): I[n]+=f[n]
        inv(r,ri);mul(I,ri,f)
        for n in range(M): t[n]=h[j,n]-f[n]
        mul(t,t,t2)
        if sh:
            for n in range(M-1,0,-1): t2[n]=t2[n-1]
            t2[0]=0
        mul(t2,ri,q)
        for n in range(M): w[n]=(q[n]+qp[n])/2
        mul(dr,w,f)
        for n in range(M): L[n]+=f[n]
        ex(L,g);mul(t2,g,gt)
        for n in range(M): w[n]=(gt[n]+tg[n])/2
        mul(dr,w,f)
        for n in range(M): Q[n]+=f[n]
        mul(ri,ri,r2);mul(Q,r2,f);mul(ec,f,k);mul(k,t,f)
        for n in range(M): kd[j,n]=k[n];F[j,n]=f[n];lp[n]=l[n];qp[n]=q[n];tg[n]=gt[n]
@nb.njit(cache=True,error_model='numpy')
def run(v,H,sh,top):
    N,M=H.shape;h=H.copy();K=np.zeros_like(h);C=np.zeros_like(h);a=np.zeros_like(h);b=np.zeros_like(h);c=np.zeros_like(h);e=np.zeros_like(h)
    for i in range(top):
        rhs(v,h,K,i,N,a,b,sh);d=v[i+1]-v[i];rhs(v,h+d*b,K+d*a,i+1,N,c,e,sh)
        for j in range(i+1,N):
            for n in range(M): h[j,n]+=d*(b[j,n]+e[j,n])/2;K[j,n]+=d*(a[j,n]+c[j,n])/2
        C[i+1]=K[i+1]
    return C,K
def expm(a):
    """series of exp(-a), a[j,n]"""
    c=np.zeros_like(a)
    for j in range(len(a)): ex(-a[j],c[j])
    return c
def zero(v,h,M):
    H=np.zeros((len(v),M));H[:,0]=h;return H
if __name__=='__main__':
    import ev_lines as EL,dn,time
    v=np.linspace(0,3,301);h=EL.L()['control'][1](v+1e-300);h=h*EL.thr(v,h,1e-10)
    t=time.time();C,_=run(v,zero(v,h,24),True,300);t=time.time()-t;x=.3
    print('sum of series against scheme, sigma=.3: %.1e'%np.abs((C*x**np.arange(24)).sum(1)-dn.run(v,h*x**.5)[2]).max(),'time',t)
    H=np.zeros((301,24));H[:,0]=.9*h;H[:,1]=h;C,_=run(v,H,False,300);x=.03
    print('expansion at .9, step .03: %.1e'%np.abs((C*x**np.arange(24)).sum(1)-dn.run(v,h*(.9+x))[2]).max())
