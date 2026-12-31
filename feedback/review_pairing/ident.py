"""Items 2 and 4: K = int (r phi_r)^2 dr/r + log(1-mu0), scaling identity (4.2), shift identity, split (5.1) a+b+c. Own evolution (core.cone); ray values recorded per cone; derivatives on the ray by differences of phi over cells."""
from core import *
from scipy.interpolate import CubicSpline as CS
@nb.njit(cache=True,error_model='numpy')
def ray(v,h0):
    N=len(v);h=h0.copy();K=np.zeros(N);a=np.zeros(N);b=np.zeros(N);c=np.zeros(N);e=np.zeros(N);A=np.zeros((10,N));f=np.zeros(N);R=np.zeros((2,N));mu=0.
    for i in range(N-1):
        cone(v,h,K,f,i,N,A,a,b);R[0,i]=A[2,N-1];R[1,i]=A[3,N-1]/A[2,N-1]
        if i==0:
            J=0.
            for j in range(1,N): J+=A[1,j]*(A[6,j]+(A[6,j-1] if j>1 else 1.))/2
            mu=np.log(J/A[2,N-1]/A[6,N-1])
        d=v[i+1]-v[i];hp=h+d*b;Kp=K+d*a;cone(v,hp,Kp,f,i+1,N,A,c,e)
        for j in range(i+1,N): h[j]+=d*(b[j]+e[j])/2;K[j]+=d*(a[j]+c[j])/2
    R[1,N-1]=h[N-1];return R,K[N-1],mu
def tr(f,x): return float(np.sum((f[1:]+f[:-1])/2*np.diff(x)))
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
BG={'pulse':lambda v:G(v,.35,.12),'osc':lambda v:np.cos(9*v)+v**2,'2 pulses':lambda v:G(v,.3,.1)-.6*G(v,.7,.12),'far':lambda v:G(v,.16,.05)+.05*G(v,.8,.065)}
def main():
    for k,f in BG.items():
        for x in (.3,.8,.99):
            for N in (400,800,1600):
                v=lin(N);h=f(v);h=h*thr(v,h)*x;e=2e-3*(1-x);(R,K,mu),(P,Kp,mp),(M,Km,mm)=[ray(v,h*q) for q in (1,1+e,1-e)];r=R[0][::-1];p=R[1][::-1];s=CS(r,p);t=lambda Z:CS(Z[0][::-1],Z[1][::-1])
                D=lambda Z:float(np.sum(np.diff(Z[1])**2/-np.diff(Z[0])*(Z[0][1:]+Z[0][:-1])/2));kap=(Kp-Km)/2/e;dm=(mp-mm)/2/e
                rr=np.linspace(max(P[0][-1],M[0][-1]),min(P[0][0],M[0][0],1),8*N+1);psi=lambda x:(t(P)(x)-t(M)(x))/2/e;ps=CS(rr[::8],psi(rr[::8]));q=ps(rr);qt=rr*ps(rr,1);ft=rr*s(rr,1);y=rr.copy();y[0]=1e-300
                ph=np.r_[h[0],np.cumsum((h[1:]+h[:-1])/2*np.diff(v))/v[1:]];th=h-ph;p0=CS(v,ph)
                o=[K-D(R)-mu, kap-2*tr(ft*qt/y,rr)-dm, tr(rr*ft*(qt+q),rr)+tr(v*th*(CS(v,ph)(v,1)*v+ph),v)+.5*dm, tr(rr*ft,rr)+tr(v*th,v)]
                a=2*tr(ft*qt*(1/y-rr),rr);b=-2*tr(rr*ft*(q-ph[-1]),rr);c=-2*tr(v*(th**2-(ph-ph[-1])**2),v);z=ft*qt/y;neg=-tr(np.minimum(z,0),rr)/tr(np.abs(z),rr)
                print(k,x,N,'errors (4.1) %.1e, d(4.1) %.1e, (4.2) %.1e, shift %.1e'%tuple(o),'| kappa %.4f a/k %.3f b/k %.3f c/k %.3f sum %.4f neg.share %.3f'%(kap,a/kap,b/kap,c/kap,(a+b+c)/kap,neg),flush=True)
main()
