"""NUMERICAL (floating point). Independent test of s_k: integrate the full 11x11 geometric-optics transport (10 metric components in the coordinates (tau,x1,x2,x3) + scalar)
along a generator xi=1 of solution 1, with Christoffel symbols from finite differences of the metric. No parallel frame is used."""
import os,sys
sys.dont_write_bytecode=True; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../rigor')
import numpy as np
from rt import load_refa
mu,C=load_refa(H+'/../rigor/ref/RefA.dat'); M,N=C[1].shape; W=np.outer(np.where(np.arange(M)==0,1,2),np.where(np.arange(N)==0,1,2)); m=np.arange(M); n=np.arange(N)
def ev(c,t,x): return ((np.exp(.5j*m*t)@(c*W))@np.cos(n*np.arccos(np.clip(x,-1,1)))).real if abs(x)<=1 else ((np.exp(.5j*m*t)@(c*W))@(np.sign(x)**n*np.cosh(n*np.arccosh(abs(x))))).real
def om(i,t,x): return ev(C[i],t,x),-ev(C[i],t,-x)                     # omega^-, omega^+
def Q(t,x): a,b=om(1,t,x); return (ev(C[0],t,x)-a-b)/(2*x)
def gt(z):                                                             # conformal metric (zeta removed), 4x4
    t,x=z[0],z[1:]; xi=np.sqrt(x@x); q=Q(t,xi); E=np.zeros((4,4)); E[0,0]=1; E[0,1:]=mu*x
    for i in range(3): E[1+i,1+i]+=mu+q*xi**2; E[1+i,1:]-=q*x[i]*x
    F=np.linalg.inv(E); return F@np.diag([-1,1,1,1.])@F.T             # rows of E = frame; g=E^-1 eta E^-T
def dz(t,x,i,s):                                                       # d(tau),d(xi) of zeta (i=2,s=mu) or phi (i=3,s=0)
    a,b=om(i,t,x); Dm,Dp=a-s,b+s; fx=(Dp+Dm)/(2*mu); return (Dp-Dm)/2-mu*x*fx,fx
k0=1e-4; prs=[(a,b) for a in range(4) for b in range(a,4)]
def rhs(t):
    z=np.array([t,1.,0,0]); g=gt(z); gi=np.linalg.inv(g); d=np.array([(gt(z+k0*e)-gt(z-k0*e))/(2*k0) for e in np.eye(4)])
    G=.5*np.einsum('cd,abd->cab',gi,np.einsum('abd->abd',d)+np.einsum('bad->abd',d)-np.einsum('dab->abd',d))
    zt,zx=dz(t,1.,2,mu); v=np.array([zt,zx,0,0]); I=np.eye(4); G=G-np.einsum('ca,b->cab',I,v)-np.einsum('cb,a->cab',I,v)+np.einsum('ab,c->cab',g,gi@v)
    pt,px=dz(t,1.,3,0); dp=np.array([pt,px,0,0]); kk=np.array([0,1.,0,0]); kt=(gi@kk)[0]   # e^{2 zeta} in k^tau
    A=np.zeros((11,11)); q=lambda s:mu+Q(s,1.); lr=-(zt+(q(t+k0)-q(t-k0))/(2*k0)/q(t))       # d log r/d tau on xi=1
    for j,(a,b) in enumerate(prs):
        for c in range(4):
            A[j,prs.index((min(c,b),max(c,b)))]+=G[c,0,a]; A[j,prs.index((min(a,c),max(a,c)))]+=G[c,0,b]
        A[j,10]=-2*(dp[a]*kk[b]+dp[b]*kk[a])/kt                        # times e^{-2 zeta}: put in outside
    return A-lr*np.eye(11),zt,lr
# unknown h=e^{2 zeta}H (same as e^{2 Lambda tau}H up to a periodic factor), scalar unchanged
nt=400; dt=2*np.pi/nt; T=[]; Z=0
R=[rhs(i*dt/2) for i in range(2*nt)]
def B(i): A,zt,lr=R[i%(2*nt)]; A=A.copy(); s=1 if (i//(2*nt))%2==0 else -1; A[:10,10]*=s; A[:10,:10]+=2*zt*np.eye(10); return A
Lam=np.mean([r[1] for r in R]); kap=1-mu/Lam; print('mu/Lambda=%.9f kappa=%.9f ; mean of dlog r/dtau / Lambda=%.6f'%(mu/Lam,kap,np.mean([r[2] for r in R])/Lam))
Y=np.eye(11); lg=[]
for p in range(12):
    for i in range(nt):
        j=2*(p*nt+i); b0,b1,b2=B(j),B(j+1),B(j+2); k1=b0@Y; k2=b1@(Y+dt/2*k1); k3=b1@(Y+dt/2*k2); k4=b2@(Y+dt*k3); Y=Y+dt/6*(k1+2*k2+2*k3+k4)
    lg.append((np.log(np.linalg.norm(Y,2)),np.log(np.linalg.norm(Y[:10,10])),np.log(abs(Y[10,10]))))
lg=np.array(lg)/(2*np.pi*Lam); d=np.diff(lg,axis=0)
print('growth rates per unit Lambda*tau (norm of Y, scalar->metric block, scalar): last half period',d[-1].round(5),' expected 1+2kappa=%.5f, 1'%(1+2*kap))
for k in (4,5,6): print(k,'s_k measured %.5f formula %.5f'%(d[-1][0]-(k-.5)*mu/Lam,3*kap-(k-1.5)*(1-kap)))
ev_=np.sort(np.log(np.abs(np.linalg.eigvals(Y)))/(12*2*np.pi*Lam)); print('Lyapunov exponents',ev_.round(4)); assert abs(d[-1][0]-1-2*kap)<1e-3 and abs(ev_[-1]-1-2*kap)<1e-3
