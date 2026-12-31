"""Label chart, all cones. State on cone y: (h(w),K(w)), w>=y. D^2K(1)[d,d]=int_0^1 q_y[d]dy, q_y=2*D(remaining K(1))[(F theta)_2,F_2], F=K_y, index 2 = t^2 coefficient produced by the first variations (d_y,kappa_y) alone.
Prints, for several y, the extreme eigenvalues of q_y relative to the weak-field form 2(1-y)^-2 P(y;d), and the check int q dy against D^2K. usage: qcone.py N M s1,s2 [names]"""
from flow import *
from qsign import L as LM
@nb.njit(cache=True,error_model='numpy')
def go(v,h,K,i0,i1):
    """Heun steps of the jets from cone i0 to i1 (h,K arrays 3xN changed in place)"""
    N=len(v);a=np.zeros((3,N));b=np.zeros((3,N));c=np.zeros((3,N));e=np.zeros((3,N))
    for i in range(i0,i1):
        rhs(v,h,K,i,N,a,b);d=v[i+1]-v[i];rhs(v,h+d*b,K+d*a,i+1,N,c,e)
        for z in range(3):
            for j in range(i+1,N): h[z,j]+=d*(b[z,j]+e[z,j])/2;K[z,j]+=d*(a[z,j]+c[z,j])/2
@nb.njit(cache=True,error_model='numpy')
def qy(v,h0,d0,Y):
    N=len(v);h=np.zeros((3,N));K=np.zeros((3,N));h[0]=h0;h[1]=d0;o=np.zeros(len(Y));i=0;a=np.zeros((3,N));b=np.zeros((3,N))
    for n in range(len(Y)):
        go(v,h,K,i,Y[n]);i=Y[n];H=h.copy();k=K.copy();H[2]=0;k[2]=0;rhs(v,H,k,i,N,a,b)
        H[1]=b[2];k[1]=a[2];go(v,H,k,i,N-1);o[n]=2*k[1,-1]
    return o
@nb.njit(parallel=True,cache=True)
def forms(v,h,B,Y):
    n=len(B);m=len(Y);D=np.zeros((n,m));Q=np.zeros((m,n,n))
    for i in nb.prange(n): D[i]=qy(v,h,B[i],Y)
    for p in nb.prange(n*(n-1)//2):
        i=int((1+np.sqrt(1+8*p))/2)
        while i*(i-1)//2>p:i-=1
        while i*(i+1)//2<=p:i+=1
        j=p-i*(i-1)//2;c=(qy(v,h,B[i]+B[j],Y)-D[i]-D[j])/2
        for q in range(m):Q[q,i,j]=c[q];Q[q,j,i]=c[q]
    for i in range(n):
        for q in range(m):Q[q,i,i]=D[i,q]
    return Q
def rel(Q,W,tol=1e-7): w,U=np.linalg.eigh(W);k=w>tol*w[-1];T=U[:,k]/np.sqrt(w[k]);return np.linalg.eigvalsh(T.T@Q@T)
if __name__=='__main__':
    N,M=int(sys.argv[1]),int(sys.argv[2]);D={**lines(),**LM}
    for nm in (sys.argv[4].split(',') if len(sys.argv)>4 else D):
        for s in map(float,sys.argv[3].split(',')):
            x=np.linspace(0,1,N);h=D[nm](x);h=h*EL.thr(x,h,1e-10)*s;B,_=basis(x,M);Y=(np.array([0,.1,.25,.5,.75,.9])*(N-1)).astype(int)
            if s==float(sys.argv[3].split(',')[0]):
                A=np.arange(0,N-1);d=np.cos(4*x);q=qy(x,h,d,A);C=run(x,h,d);print(nm,s,'check int q dy %.5f D2K %.5f'%(((q[1:]+q[:-1]).sum()/2+q[-1])*x[1],2*C[2,-1]))
            Q=forms(x,h,B,Y);W=forms(x,0*h,B,Y);print(nm,s,'K %.3f'%run(x,h,h)[0,-1],' '.join('y%.2f: %.3f..%.1f(neg %d)'%(x[y],*(lambda E:(E[0],E[-1],(E<0).sum()))(rel(Q[i],W[i]))) for i,y in enumerate(Y)),flush=True)
