"""Operator V_z of BARRIER.md 3.2 as a dense matrix in L2([0,H]; norm int gamma e^{beta xi} Theta^2 dx).
Conjugated by e^{ct}: (d_t + c - T)u = F, u(H)=-u(0) (z=e^{cH+i*al}), V F = M u. Forcing basis: cubic B-splines in xi (spacing Dl, range Xs) times time nodes.
Exact trial pairs (no flow needed): F=(d_t+c-T)u  ->  V F = M u for every antiperiodic u; used with u=h and u=D=h-(1-x)h_x."""
import os,sys,json; os.environ.setdefault('VECLIB_MAXIMUM_THREADS','2'); HERE=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True
sys.path[:0]=[os.path.dirname(HERE)+'/barrier']
import numpy as np
from cases import make,PATH,ROUGH,CSS
from volt import setup
from scipy.interpolate import BSpline
def basis(xi,h0,X):
    """cubic B-splines, knot spacing h0 for xi<2.4, then growing by 1.25 up to 5 h0 (<=.5)"""
    k=[0.]
    while k[-1]<X: k.append(k[-1]+(h0 if k[-1]<2.4 else min(1.25*(k[-1]-k[-2]),5*h0,.5)))
    k=np.r_[[0]*3,k,[k[-1]]*3]; m=len(k)-4; return np.array([np.nan_to_num(BSpline(k,np.eye(m)[j],3,extrapolate=False)(xi)) for j in range(m-3)]).T
def gram(b,t,be): T=b.x[:,None]*b.E1; return np.sqrt(np.abs(b.C[-1]*b.e)*b.co(t)['gam']*np.exp(be*b.G.xi))[:,None]*T
def CE(b,nt=24,h=1e-3):
    r=[]
    for k in range(nt):
        t=b.t0+(k+.5)*b.H/nt; r.append((1+b.co(t)['m']+(np.log(b.co(t+h)['gam'])-np.log(b.co(t-h)['gam']))/2/h).max()/2)
    return np.mean(r),np.max(r)
class V:
    def __init__(s,b,be=0.,Dl=.1,Xs=9.):
        s.b=b; s.S=setup(b,0.); n,dt=s.S['n'],s.S['dt']; s.B=basis(b.G.xi,Dl,Xs); s.t=b.t0+np.arange(n+1)*dt; s.w=np.full(n+1,dt); s.w[[0,-1]]/=2
        s.g=[gram(b,t,be) for t in s.t]; qr=[np.linalg.qr(g@s.B) for g in s.g]; s.Q=[q for q,_ in qr]; s.R=[r for _,r in qr]; s.m=s.B.shape[1]
    def mat(s,c,al=0.):
        """whitened matrix: columns = orthonormal forcing basis; rows = full output norm (time by time)"""
        S,n,dt,m=s.S,s.S['n'],s.S['dt'],s.m; N=S['N']; K=(n+1)*m; z=np.exp(c*s.b.H+1j*al) if al else np.exp(c*s.b.H)
        ty=complex if al else float; F=np.zeros((n+1,N,K),ty)
        for k in range(n+1): F[k][:,k*m:(k+1)*m]=s.B@np.linalg.inv(s.R[k])/np.sqrt(s.w[k])*np.exp(c*k*dt)
        def step(y,j): return S['A'][j]@(y+dt/2*F[j])+dt/2*F[j+1]
        y=np.zeros((N,K),ty)
        for j in range(n): y=step(y,j)
        y=np.linalg.solve(z*np.eye(N)-S['P0'],S['sg']*y); out=[]
        for j in range(n+1):
            out.append(np.sqrt(s.w[j])*np.exp(-c*j*dt)*(s.g[j]@(S['M'][j]@y)))
            if j<n: y=step(y,j)
        return np.concatenate(out)
    def white(s,U): return np.concatenate([np.sqrt(s.w[j])*(s.g[j]@U[j]) for j in range(len(U))])   # U[j]: W-vector at time node j, conjugated frame
    def coef(s,f):  N=len(s.g[0]); return np.concatenate([s.Q[j].T@f[j*N:(j+1)*N] for j in range(len(s.t))])
    def square(s,A): N=len(s.g[0]); return np.concatenate([s.Q[j].T@A[j*N:(j+1)*N] for j in range(len(s.t))])
    def trial(s,c,kind):
        """(F_u, M u) as W-vectors on the time nodes, for u=h or D (W-form: w or w-w_xi)"""
        b=s.b; h=1e-3; f=(lambda t:b.wt(t)) if kind=='h' else (lambda t:(lambda w:w-b.D@w)(b.wt(t))); F,MU=[],[]
        for t in s.t:
            A,B,M,_=b.L(t,parts=True); u=f(t); F.append((f(t+h)-f(t-h))/2/h+c*u-(A+B)@u); MU.append(M@u)
        return F,MU
if __name__=='__main__':
    import time; t0=time.time()
    b=make('path 1',10.,.05); v=V(b); print('setup',time.time()-t0,v.m,len(v.t),flush=True); A=v.mat(2.263); print('mat',A.shape,time.time()-t0,flush=True)
    k=np.linalg.eigvals(v.square(A)); k=k[np.argsort(-abs(k))][:5]; print('kappa at c=2.263 (crit.log: 1.419, -0.262+-0.678i, 0.647):',np.round(k,3))
    for kd in 'hD':
        F,MU=v.trial(2.263,kd); f,mu=v.white(F),v.white(MU); x=v.coef(f); print(kd,'spline part of F',np.linalg.norm(x)/np.linalg.norm(f),'V F - M u rel.',np.linalg.norm(A@x-mu)/np.linalg.norm(mu))
    print('singular values',np.round(np.linalg.svd(A,compute_uv=False)[:6],3),time.time()-t0)
