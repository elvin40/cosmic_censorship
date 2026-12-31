"""Taylor series in t of the Bondi evolution for several massless fields with weights: covariance t*sum_f a_f h_f(w)h_f(w').
run(v,H,a,M) -> K[j,:] at arrival of ray j. H: (F,N). Scheme of review_scan/dn.py (Heun, trapezoid)."""
import numpy as np,numba as nb
@nb.njit(error_model='numpy')
def mul(a,b,c):
    for n in range(len(a)):
        s=0.
        for k in range(n+1): s+=a[k]*b[n-k]
        c[n]=s
@nb.njit(error_model='numpy')
def ex(a,c):
    c[0]=np.exp(a[0])
    for n in range(1,len(a)):
        s=0.
        for k in range(1,n+1): s+=k*a[k]*c[n-k]
        c[n]=s/n
@nb.njit(error_model='numpy')
def inv(a,c):
    c[0]=1/a[0]
    for n in range(1,len(a)):
        s=0.
        for k in range(1,n+1): s+=a[k]*c[n-k]
        c[n]=-s*c[0]
@nb.njit(error_model='numpy')
def rhs(v,h,K,i,N,a,kd,Fd):
    F,_,M=h.shape;Z=lambda:np.zeros(M)
    ec=Z();l=Z();lp=Z();dr=Z();r=Z();L=Z();Q=Z();qp=Z();tg=Z();ri=Z();t2=Z();q=Z();g=Z();gt=Z();w=Z();r2=Z();k=Z();f=Z();I=np.zeros((F,M));t=np.zeros((F,M))
    ex(-K[i],ec);lp[:]=ec;kd[i]=0;Fd[:,i]=0
    for j in range(i+1,N):
        d=v[j]-v[j-1];ex(-K[j],l)
        for n in range(M): dr[n]=(l[n]+lp[n])*d/2;r[n]+=dr[n]
        inv(r,ri);t2[:]=0
        for m in range(F):
            for n in range(M): w[n]=(h[m,j,n]+h[m,j-1,n])/2
            mul(dr,w,f)
            for n in range(M): I[m,n]+=f[n]
            mul(I[m],ri,f)
            for n in range(M): t[m,n]=h[m,j,n]-f[n]
            mul(t[m],t[m],f)
            for n in range(M-1): t2[n+1]+=a[m]*f[n]
        mul(t2,ri,q)
        for n in range(M): w[n]=(q[n]+qp[n])/2
        mul(dr,w,f)
        for n in range(M): L[n]+=f[n]
        ex(L,g);mul(t2,g,gt)
        for n in range(M): w[n]=(gt[n]+tg[n])/2
        mul(dr,w,f)
        for n in range(M): Q[n]+=f[n]
        mul(ri,ri,r2);mul(Q,r2,f);mul(ec,f,k);kd[j]=k
        for m in range(F): mul(k,t[m],f);Fd[m,j]=f
        for n in range(M): lp[n]=l[n];qp[n]=q[n];tg[n]=gt[n]
@nb.njit(cache=True,error_model='numpy')
def run(v,H,a,M):
    F,N=H.shape;h=np.zeros((F,N,M));h[:,:,0]=H;K=np.zeros((N,M));C=np.zeros((N,M));A=np.zeros((N,M));B=np.zeros((F,N,M));c=np.zeros((N,M));e=np.zeros((F,N,M))
    for i in range(N-1):
        rhs(v,h,K,i,N,a,A,B);d=v[i+1]-v[i];rhs(v,h+d*B,K+d*A,i+1,N,a,c,e)
        for j in range(i+1,N): K[j]+=d*(A[j]+c[j])/2;h[:,j]+=d*(B[:,j]+e[:,j])/2
        C[i+1]=K[i+1]
    return C
def W(v,H,a,M):
    "coefficients of 1-exp(-K) at the last ray"
    c=np.zeros(M);ex(-run(v,np.atleast_2d(H).astype(float),np.array(a,float),M)[-1],c);c=-c;c[0]=0;return c
def mixed(v,H,n):
    "coefficient of a_1...a_n (n=number of fields) in W, by inclusion-exclusion"
    s=0.
    for b in range(1,2**n):
        a=[(b>>i)&1 for i in range(n)];s+=(-1)**(n-sum(a))*W(v,H,a,n+1)[n]
    return s
def grid(N,p=1.): # clustering at v=1 for p>1
    x=np.linspace(0,1,N);return 1-(1-x)**p
if __name__=='__main__':
    for N in (101,201,401):
        v=grid(N);w=W(v,v,[1.],5);print(N,w,'exact 1/24, 37/17280 =',1/24,37/17280)
    # rotation invariance: fields (f,g) with weights 1,1 depend on covariance only
    v=grid(101);f,g=v,np.cos(3*v);c,s=np.cos(.7),np.sin(.7);print(W(v,[f,g],[1,1],5)-W(v,[c*f-s*g,s*f+c*g],[1,1],5))
