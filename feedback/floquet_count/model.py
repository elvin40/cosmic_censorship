"""Variational model: field x in R^2, x_tt - Lap x = grad(U(theta)/rho^2), U=U0 cos(theta). Homogeneous solution rho^2=2c(-t), theta = pendulum in s, alternating.
Radial linear perturbations inside the past cone, z=r/(-t), T=-log(-t). Relative size y=dx/sqrt(-t). Map over half a period composed with theta->-theta."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
U0=1.
def hess(x1,x2):                               # Hessian of F=U0 x1/(x1^2+x2^2)^{3/2}
    import math
    R=x1*x1+x2*x2; f=R**-1.5; a=-3*R**-2.5; b=15*R**-3.5
    return U0*np.array([[3*x1*a+x1**3*b, x2*a+x1*x1*x2*b],[x2*a+x1*x1*x2*b, x1*a+x1*x2*x2*b]])
def orbit(thm):
    c=np.sqrt(2*U0*np.cos(thm))                # I=-c^2/2=-U0 cos(thm)
    # theta_s^2/2 = U0(cos th - cos thm), ds = dT/(2c)
    f=lambda T,y:[y[1]/(2*c),-U0*np.sin(y[0])/(2*c)]
    ev=lambda T,y:y[0]; ev.direction=-1; ev.terminal=True
    s=solve_ivp(f,[0,1e3],[0,np.sqrt(2*U0*(1-np.cos(thm)))],events=ev,rtol=1e-12,atol=1e-13,dense_output=True,first_step=1e-3); return c,s.t_events[0][0],s.sol
def bgx(c,sol,T): th=sol(T)[0]; return np.sqrt(2*c)*np.cos(th),np.sqrt(2*c)*np.sin(th)
def run(thm,N):
    c,H,sol=orbit(thm); j=np.arange(N); X=np.cos(np.pi*(2*j+1)/(4*N)) if 0 else np.cos(np.pi*j/(2*N-1)); M=2*N
    xx=np.cos(np.pi*np.arange(M)/(M-1)); cc=np.ones(M);cc[0]=cc[-1]=2; cc*=(-1.)**np.arange(M); dX=xx[:,None]-xx[None]+np.eye(M); Df=np.outer(cc,1/cc)/dX; Df-=np.diag(Df.sum(1)); D2f=Df@Df
    fold=lambda A:A[:N,:N]+A[:N,:N-1:-1]; z=xx[:N]; D=fold(Df);D2=fold(D2f)   # even functions of z
    I=np.eye(N); Z=np.diag(z); 
    # dx = e^{-T/2} y(T,z), x_t: d_t = e^{T}(d_T+z d_z). y_TT = -2z y_Tz -(1-1/2-1/2) y_T ... built from K=(d_T -1/2 + z d_z): x_tt = e^{2T}e^{-T/2}(K+1)K y
    K0=Z@D-0.5*I                               # K=d_T+K0 ; p=K y ; p_T = -K0 p - p + Lap y + Hess y
    Lap=D2+np.diag(2/z)@D
    def rhs(T,Y):
        y=Y.reshape(4*N,-1); H_=hess(*bgx(c,sol,T)); a,b,p,q=y[:N],y[N:2*N],y[2*N:3*N],y[3*N:]
        return np.concatenate([p-K0@a,q-K0@b,-K0@p-p+Lap@a+H_[0,0]*a+H_[0,1]*b,-K0@q-q+Lap@b+H_[1,0]*a+H_[1,1]*b]).ravel()
    s=solve_ivp(rhs,[0,H],np.eye(4*N).ravel(),rtol=1e-10,atol=1e-12,method='DOP853'); P=s.y[:,-1].reshape(4*N,-1); P[N:2*N]*=-1; P[3*N:]*=-1
    w=np.linalg.eigvals(P); w=w[np.argsort(-abs(w))]; return c,H,w
for thm in ((.5,1.,1.4) if __name__=='__main__' else ()):
    for N in (8,12):
        c,H,w=run(thm,N); print('theta_max %.1f half period in T %.4f N %d rates ln|w|/H:'%(thm,H,N),np.round(np.log(abs(w[:8]))/H,4),'w',np.round(w[:4],4),flush=True)
