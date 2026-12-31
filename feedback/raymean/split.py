"""Split of kap/2 for the last ray: P0 (field scaled, radii fixed) + Ra (radii change, field fixed) + Rb (field changes beyond scaling, radii fixed), fields and radii as functions of the labels on each cone.
kap/2 = P0+Ra+Rb exactly (K_y is a functional of h(y,.) and lam(y,.) on the cone). Note: Ra+Rb is NOT the eta part of identity (5.1). The eta part is Mc+Ra+Rb, Mc = effect of the scaled field on nu (RAYMEAN.md 12.1). Also Hout(0), D(V), T, a0, min over the triangle of S=-dr/ds and of dK."""
from core import *
@nb.njit(**O)
def run2(v,h0):
    N=len(v);h=h0.copy();hd=h0.copy();K=np.zeros(N);Kd=np.zeros(N);A=np.zeros((5,N));B=np.zeros((5,N));X=np.zeros((5,N));o=np.zeros(1);z=np.zeros(N)
    T=0.;P0=0.;Ra=0.;Rb=0.;mS=1e300;mK=1e300;L=N-1
    for i in range(N-1):
        rhs(v,h,K,hd,Kd,i,N,A,o);d=v[i+1]-v[i]
        if not np.isfinite(o[0]) or o[0]>.995: return np.full(8,np.nan)
        S=0.
        for j in range(i+1,N):
            S+=(v[j]-v[j-1])/2*(np.exp(-K[j])*Kd[j]+np.exp(-K[j-1])*Kd[j-1])
            if i>0:
                if S/v[j]<mS: mS=S/v[j]
                if Kd[j]<mK: mK=Kd[j]
        w=d/2 if i==0 else (v[i+1]-v[i-1])/2                                    # trapezoid; integrand vanishes at the center
        rhs(v,h,K,h,z,i,N,X,o);P0+=w*X[2,L]/2
        rhs(v,h,K,z,Kd,i,N,X,o);Ra+=w*X[2,L]/2
        rhs(v,h,K,hd-h,z,i,N,X,o);Rb+=w*X[2,L]/2
        rhs(v,h+d*A[1],K+d*A[0],hd+d*A[3],Kd+d*A[2],i+1,N,B,o)
        for j in range(i+1,N):
            K[j]+=d*(A[0,j]+B[0,j])/2;h[j]+=d*(A[1,j]+B[1,j])/2;Kd[j]+=d*(A[2,j]+B[2,j])/2;hd[j]+=d*(A[3,j]+B[3,j])/2
        T+=d*(A[4,L]+B[4,L])/2
        if not K[i+1]<12.: return np.full(8,np.nan)
    return np.array([K[L],Kd[L]/2,T/v[L],P0,Ra,Rb,mS,mK])
def cone0(v,h):
    """on the initial cone: log(1+a0), Hout(0)"""
    d=np.diff(v);c=lambda f:np.r_[0,np.cumsum((f[1:]+f[:-1])*d/2)];p=np.r_[h[0],c(h)[1:]/v[1:]];q=np.r_[0,(h-p)[1:]**2/v[1:]];A=c(q);e=np.exp(A);m=c(e)[-1]/v[-1];return A[-1]-np.log(m),c(A*e)[-1]/v[-1]/m-np.log(m)
if __name__=='__main__':
    import sys;sys.path[:0]=['../order2','../order_proof','../review_scan','../refcode'];import red
    F=dict(red.FAM);F['step .2']=lambda v:np.tanh((v-.6)/.15)
    print('data s/s* N | K kap/2 T gap | P0-K-T, Ra, Rb, (sum-gap)/gap | min S/v, min dK over triangle | log(1+a0), Hout(0), D(V)')
    for nm,f0 in F.items():
        v=np.linspace(0,3,401);f=lambda v:f0(v)-f0(np.zeros(1))[0];s=thr(v,f(v),30)
        for x in (.1,.5,.9,.99,.999):
            for N in (401,801):
                v=np.linspace(0,3,N);K,k,T,P0,Ra,Rb,mS,mK=run2(v,x*s*f(v));L,H=cone0(v,x*s*f(v));g=k-K-T
                print('%-7s %.3f %d | %.3e %.3e %.2e %.3e | %.2e %.2e %.2e %.4f | %.1e %.1e | %.2e %.2e %.2e'%(nm,x,N,K,k,T,g,P0-K-T,Ra,Rb,(P0+Ra+Rb-K-T-g)/g,mS,mK,L,H,g-H+T),flush=True)
