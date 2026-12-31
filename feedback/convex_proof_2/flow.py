"""Autonomous form. x=r/rho, s=-log rho, h_s=X(h)=(B-x)h_x+B_x theta, B=gb/gb(1); K_s=k(h)=B_x(1)=g(1)/gb(1)-1; K(h)=int_0^infty k ds.
Check: DK(h)[X(h)]=-k(h). Then Q_h[d,d]=D^2k[d,d]+DK(h)[D^2X[d,d]] and D^2K=int Q ds. Smallest/largest eigenvalue of Q relative to 2 int theta_d^2 dx, B-spline basis."""
import sys;sys.path[:0]=['../convex_proof','../pairing','../review_scan','../scan']
from jet import *
from scipy.interpolate import BSpline
import scipy.linalg as sl
@nb.njit(parallel=True,cache=True)
def grad(v,h):
    N=len(v);p=np.zeros(N);K=run(v,h,h)[0,-1]
    for i in nb.prange(N):
        d=np.zeros(N);d[i]=1.;p[i]=run(v,h,d)[1,-1]
    return p,K
def cu(f,d): return np.r_[0,np.cumsum((f[1:]+f[:-1])/2)*d]
def th(x,h): m=cu(h,x[1]);m[1:]/=x[1:];m[0]=h[0];return h-m
def Xk(x,h,hx,e,ex_):
    """t^0,t^1,t^2 coefficients of X(h+t e) and k"""
    d=x[1];t,u=th(x,h),th(x,e);q=np.zeros((3,len(x)));q[0,1:]=t[1:]**2/x[1:];q[1,1:]=2*t[1:]*u[1:]/x[1:];q[2,1:]=u[1:]**2/x[1:]
    A=[cu(z,d) for z in q];g=ex(A);J=[cu(z,d) for z in g];gb=tuple(np.r_[g[i][0],J[i][1:]/x[1:]] for i in range(3));one=inv(tuple(z[-1] for z in gb));B=mul(gb,one)
    Bx=tuple(np.r_[0,z[1:]/x[1:]] for z in mul(tuple(g[i]-gb[i] for i in range(3)),one))
    X=[(B[0]-x)*hx+Bx[0]*t,(B[0]-x)*ex_+B[1]*hx+Bx[0]*u+Bx[1]*t,B[1]*ex_+B[2]*hx+Bx[1]*u+Bx[2]*t]
    return X,[z[-1] for z in Bx],B,Bx
def basis(x,M):
    k=3;kn=np.r_[[0]*k,np.linspace(0,1,M-k+1),[1]*k];S=[BSpline(kn,np.eye(M)[i],k) for i in range(M)];return np.array([s(x) for s in S]),np.array([s(x,1) for s in S])
def Qmat(x,h,p,M):
    hx=np.gradient(h,x,edge_order=2);b,bx=basis(x,M);f=lambda i,j:(lambda r:2*(r[1][2]+p@r[0][2]))(Xk(x,h,hx,b[i]+(b[j] if j!=i else 0),bx[i]+(bx[j] if j!=i else 0)))
    Q=np.zeros((M,M));W=np.zeros((M,M));T=np.array([th(x,z) for z in b])
    for i in range(M):Q[i,i]=f(i,i)
    for i in range(M):
        for j in range(i):Q[i,j]=Q[j,i]=(f(i,j)-Q[i,i]-Q[j,j])/2
    w=np.full(len(x),x[1]);w[[0,-1]]/=2;return Q,2*(T*w)@T.T
def lines(): return {'control':lambda v:EL.L()['control'][1](3*v+1e-300),'pair':lambda v:EL.L()['pair'][1](5.2*v+1e-300),'rand1':lambda v:EL.L()['rand1'][1](4*v+1e-300),'rand3':lambda v:EL.L()['rand3'][1](4*v+1e-300),'v2':lambda v:v**2,'cos5':lambda v:np.cos(5*v)}
if __name__=='__main__':
    for nm,f in lines().items():
        for s in (.1,.5,.9,.99):
            o=[]
            for N in (201,401):
                x=np.linspace(0,1,N);h=f(x);h=h*EL.thr(x,h,1e-9)*s;p,K=grad(x,h);X,k,_,_=Xk(x,h,np.gradient(h,x,edge_order=2),h,0*h);Q,W=Qmat(x,h,p,16);w,U=np.linalg.eigh(W);T=U[:,1:]/np.sqrt(w[1:]);E=np.linalg.eigvalsh(T.T@Q@T)
                o.append('K %.4f DK[X]+k %.1e (k %.3g) Q eig min %.4f max %.3f'%(K,p@X[0]+k[0],k[0],E[0],E[-1]))
            print(nm,s,' | '.join(o),flush=True)
