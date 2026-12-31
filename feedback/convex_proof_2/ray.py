"""Ingoing-ray formulation. G(H)=log[(1/V) int_0^V exp(int_0^r Theta^2 ds/s) dr], Theta=H-(1/r)int H.
Checks: (1) K(V;h)=G(H), H=d(r phi)/dr on the ray v=V. (2) the map S:h->H is an involution. (3) int H dr and int r H dr: conserved up to sign. (4) split D^2K = D^2G[dH,dH] + DG[d^2H]."""
import sys;sys.path[:0]=['../convex_proof','../pairing','../review_scan','../scan']
from gauge import *
from scipy.interpolate import CubicSpline
def S(v,h):
    """returns r (increasing) and r*phi on the ray V=v[-1], and K(V)"""
    O=fields(v,h,0*h);K=O[0,0];H=O[1,0];r=O[2,0];l=np.exp(-K);N=len(v);psi=np.zeros(N);d=v[1]-v[0]
    for i in range(N-1): q=H[i,i:]*l[i,i:];psi[i]=((q[1:]+q[:-1])/2).sum()*d
    return r[:,-1][::-1],psi[::-1],K[-1,-1]
def Hof(v,h):
    r,p,K=S(v,h);c=CubicSpline(r,p);return c(v,1),K
def G(v,H):
    d=v[1]-v[0];cu=lambda f:np.r_[0,np.cumsum((f[1:]+f[:-1])/2)*d];m=cu(H);m[1:]/=v[1:];m[0]=H[0];t=H-m;q=np.r_[0,t[1:]**2/v[1:]];return np.log(cu(np.exp(cu(q)))[-1]/v[-1])
if __name__=='__main__':
    for nm,x in (('control',.6),('control',.95),('rand1',.95),('pair',.9)):
        R,f=EL.L()[nm]
        for N in (301,601,1201):
            v=np.linspace(0,R,N);h=f(v+1e-300);h=h*EL.thr(v,h,1e-9)*x;H,K=Hof(v,h);b,K2=Hof(v,H);tz=lambda q:((q[1:]+q[:-1])/2).sum()*(v[1]-v[0])
            th=lambda q:q-np.r_[q[0],(np.cumsum((q[1:]+q[:-1])/2)*(v[1]-v[0]))/v[1:]]
            print(nm,x,N,'K %.5f G(H)-K %.1e | involution max err %.1e (size %.2f) | int H diff %.1e | int r Theta sum %.1e (size %.3f) | K(H) %.5f G(h) %.5f'%(K,G(v,H)-K,abs(b-h).max(),abs(h).max(),tz(H)-tz(h),tz(v*th(H))+tz(v*th(h)),tz(v*th(h)),K2,G(v,h)),flush=True)
        # split of the second derivative, 8 cosines and the bump at the end
        N=401;v=np.linspace(0,R,N);h=f(v+1e-300);h=h*EL.thr(v,h,1e-9)*x;B=[np.cos(k*np.pi*v/R)*abs(h).max() for k in range(1,9)];e=2e-3;H0=Hof(v,h)[0]
        n=len(B);D={};
        def second(d):
            a,b=Hof(v,h+e*d),Hof(v,h-e*d);p=(a[0]-b[0])/2;m=(a[0]+b[0])/2-H0;T=(G(v,a[0])+G(v,b[0])-2*G(v,H0))/e**2;A=(G(v,H0+p)+G(v,H0-p)-2*G(v,H0))/e**2;return np.array([T,A,T-A])
        X=np.zeros((3,n,n))
        for i in range(n): X[:,i,i]=second(B[i])
        for i in range(n):
            for j in range(i): X[:,i,j]=X[:,j,i]=(second(B[i]+B[j])-X[:,i,i]-X[:,j,j])/2
        w,U=np.linalg.eigh(X[0]);T=U/np.sqrt(abs(w));print(nm,x,'Hess K min eig %.3e; relative to Hess K: D2G[dH,dH] eigs %.3f..%.3f, DG[d2H] %.3f..%.3f'%(w[0],*np.linalg.eigvalsh(T.T@X[1]@T)[[0,-1]],*np.linalg.eigvalsh(T.T@X[2]@T)[[0,-1]]),flush=True)
