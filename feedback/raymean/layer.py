"""Strong-field end, last ray, datum h=v, v^2 and the adv3 datum; geometric grids. Checks: K = Amax - log(1+a0); T <= log(1+a0); fraction of the ray with A > Amax - 1; where kappa comes from."""
import json;from core import *;from lastgeo import geo,dat
from split import cone0
@nb.njit(**O)
def ray(v,h0):
    """A on the last ray: (r,K(y,V),a) per cone"""
    N=len(v);h=h0.copy();K=np.zeros(N);z=np.zeros(N);A=np.zeros((5,N));B=np.zeros((5,N));o=np.zeros(1);R=np.zeros((3,N))
    for i in range(N-1):
        r=0.
        for j in range(i+1,N): r+=(v[j]-v[j-1])*(np.exp(-K[j])+np.exp(-K[j-1]))/2
        rhs(v,h,K,z,z,i,N,A,o);d=v[i+1]-v[i];R[0,i]=r;R[1,i]=K[N-1]
        # 1+a = g/gbar on the cone
        C=np.exp(-K[i]);R[2,i]=0.
        # recompute L,J
        L=0.;J=0.;p=0.;rr=0.;q0=0.;g0=1.
        for j in range(i+1,N):
            dr=(v[j]-v[j-1])*(np.exp(-K[j])+np.exp(-K[j-1]))/2;rr+=dr;p+=dr*(h[j]+h[j-1])/2;q=(h[j]-p/rr)**2/rr;L+=dr*(q+q0)/2;g=np.exp(L);J+=dr*(g+g0)/2;q0=q;g0=g
        R[2,i]=g0*r/J-1
        rhs(v,h+d*A[1],K+d*A[0],z,z,i+1,N,B,o)
        for j in range(i+1,N): K[j]+=d*(A[0,j]+B[0,j])/2;h[j]+=d*(A[1,j]+B[1,j])/2
    R[1,N-1]=K[N-1];return R
for nm,f in (('v',lambda v:v),('v^2',lambda v:v*v),('adv3 datum',dat)):
    v=geo(50,1e-6);g=f(v);s=thr(v,g,40)
    for e in (.7,.1,1e-2,1e-3,1e-4):
        R=run(v,(1-e)*s*g,.9999)[1][:,-1];Q=ray(v,(1-e)*s*g);K=R[0];A=K-Q[1]+np.log1p(Q[2]);L,H=cone0(v,(1-e)*s*g)
        r=Q[0];w=lambda c:r[np.nonzero(A>A[0]-c)[0][-1]] ;y=A[0]/2;i=np.nonzero(A>y)[0][-1]
        print('%-10s 1-s/s* %.0e | K %.4f kap/2 %.4g Amax %.4f Amax-log(1+a0)-K %.1e | T %.4f log(1+a0) %.4f | r(A>Amax-1)/V: outside r=%.2e | r where A=Amax/2: %.2e | kap/2/(K+T) %.4g kap/2-(e^K-1)-T %.4g kap(1-s/s*) %.3f'%(nm,e,K,R[1]/2,A[0],A[0]-L-K,R[2],L,w(1),r[i],R[1]/2/(K+R[2]),R[1]/2-np.expm1(K)-R[2],R[1]*e),flush=True)
