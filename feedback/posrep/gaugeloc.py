"""Taylor coefficients c1..c4 of w in sigma at fixed label y (series) and at fixed central proper time u=int_0^y exp(-K(y',y'))dy' (composition of the series with Y(u;sigma)). Interior labels."""
from taylor import *
from scipy.interpolate import CubicSpline as CS
from numpy.polynomial import polynomial as P
def go2(nm,gr,f,N,n=4):
    v,vp=gr(N);h=f(v);h=h-h[0];return v,vp,h
def fixedu(v,W,n=4):
    """W (cone, order 1..n, ray): returns same at fixed u, u grid = cone labels. Y=y+sum d_k sigma^k from Y_u = 1/lambda(Y,Y)"""
    y=v[::2];M=len(y);N=len(v);c=np.zeros((n+1,M))
    for k in range(1,n+1): c[k]=np.array([W[i,k-1,2*i] for i in range(M)])
    # 1/(1-w_c)
    q=np.zeros((n+1,M));q[0]=1
    for k in range(1,n+1): q[k]=sum(c[j]*q[k-j] for j in range(1,k+1))
    F=[CS(y,q[k]) for k in range(n+1)];G=[]
    # RK4-free: solve order by order. Y_k' = [sigma^k] sum_j q_j(Y)
    d=np.zeros((n+1,M))
    def comp(fun,jmax,k,d):      # [sigma^k] of fun(u+d(sigma)), fun callable derivative
        tot=np.zeros(M);pw=np.zeros((n+1,M));pw[0]=1;fac=1.
        for m in range(0,k+1):
            if m: pw=np.array([sum((pw[a]*d[b-a] for a in range(0,b)),np.zeros(M)) for b in range(n+1)]);fac*=m
            tot=tot+fun(y,min(m,3))*pw[k]/fac if m<=3 else tot
        return tot
    for k in range(1,n+1):
        rhs=sum(comp(F[j],0,k-j,d) for j in range(1,k+1));d[k]=CS(y,rhs).antiderivative()(y)
    return d
if __name__=='__main__':
    n=4
    for nm,(gr,f) in [(k,z) for k,z in data().items() if k in('stored minimizer cos','stored minimizer last')]:
        if nm.startswith(('thin','slow','stored minimizer step')): continue
        for N in (241,481):
            v,vp,h=go2(nm,gr,f,N);s=thr(v,vp,h) if N==241 else s;W=wser(v,vp,s*h,n);y=v[::2];d=fixedu(v,W,n);o=[]
            for j in range(N//4*2,N,max(2,N//40*2)):
                m=j//2+1;yy=y[:m];S=[CS(yy,W[:m,k,j]) for k in range(n)]
                D=d[:,:m]
                def comp(fun,k):
                    tot=np.zeros(m);pw=np.zeros((n+1,m));pw[0]=1;fac=1.
                    for a in range(0,min(k,3)+1):
                        if a: pw=np.array([sum((pw[e]*D[b-e] for e in range(0,b)),np.zeros(m)) for b in range(n+1)]);fac*=a
                        tot=tot+fun(yy,a)*pw[k]/fac
                    return tot
                U=[sum(comp(S[q-1],k-q) for q in range(1,k+1)) for k in range(1,n+1)];ok=np.arange(m)>=6;ok[-(8*(N-1)//240):]=False
                R3=np.where(ok,U[2]/U[0]**3,np.inf);i3=int(np.argmin(R3));loc=globals().setdefault('loc',[]);loc.append((float(R3[i3]),float(yy[i3]),float(v[j]),[float(U[q][i3]) for q in range(3)],[float(W[i3,q,j]) for q in range(3)]));o.append([np.min((U[k]/U[0]**(k+1))[ok]) for k in range(1,n)]+[np.min((W[:m,k,j]/W[:m,0,j]**(k+1))[ok]) for k in range(1,n)])
            print('%-24s N %d fixed u: %s | fixed y: %s'%(nm,N,*[' '.join('%.3g'%q for q in np.min(o,0)[a:a+3]) for a in (0,3)]),flush=True)

            print(min(loc));loc.clear()
