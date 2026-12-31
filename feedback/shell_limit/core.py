"""Core-only limit quantities. c(u)=lapse ratio at the last ray, T(y)=int c du, P(y)=int_0^y 2 M c du (M=mass on the last ray).
jets in the amplitude s, order 2. RT=s T_s/(2(T-y)), RP=s P_s/(2P); the ordering of the core implies both >=1. TS=s T_s/(2T) must be >=0. TC = s^4 T_{sigma sigma}*4 = s^2 T_ss - s T_s."""
import sys,os,json;sys.path.insert(0,os.path.abspath('../refcode'));sys.path.insert(0,os.path.abspath('../logconvex'))
from ref import *
from scipy.integrate import cumulative_simpson as csi
from numpy.polynomial.legendre import leggauss
_X,_W=leggauss(8);_X=(_X+1)/2;_W=_W/2
def grid2(R,N,eps):
    L=np.arcsinh(R/eps);x=np.linspace(0,1,N);v=eps*np.sinh(L*x);v[-1]=R;return v,np.hypot(v,eps)*L/(N-1)
def hof(p,v):
    dv=np.diff(v);return np.concatenate([[0],np.cumsum((p(v[:-1,None]+dv[:,None]*_X)*_W).sum(1)*dv)])+v*p(v)
def m3(a,b): return np.array([a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[1]*b[1]+a[2]*b[0]])
def d3(a,b):
    c0=a[0]/b[0];c1=(a[1]-c0*b[1])/b[0];return np.array([c0,c1,(a[2]-c0*b[2]-c1*b[1])/b[0]])
def quant(v,vp,h,s,full=0):
    N=len(v);H=np.zeros((3,N));H[0]=s*h;H[1]=h;A,E,C,T_,last,n=go(v,vp,H,store=2,jump=1e9)
    if last<N-1 or n<N or not np.nanmax(C[:,8])<.02: return None
    J=N-1;i=np.arange(0,N-1,2);A=A[:len(i),:,:,J];r,nu,m=[A[:,q].T for q in (1,2,3)]
    q=d3(2*m,r);q=-q;q[0]+=1;c=-d3(nu,q)/vp[i];c1=c.copy();c1[0]-=1;x=np.arange(len(i))*2.;y=v[i];w=vp[i]
    I=lambda f:np.array([csi(g*w,x=x,initial=0) for g in f])
    T=I(c);P=I(2*m3(c,m));Sy=I(c1)[0]
    o=dict(y=y,T=T,P=P,c=c,m=m,cerr=float(np.nanmax(C[:,8])),L0=float(np.log(c[0,0])))
    with np.errstate(all='ignore'):
        o['RT']=s*T[1]/(2*Sy);o['RP']=s*P[1]/(2*P[0]);o['TS']=s*T[1]/(2*T[0]);o['TC']=2*s*s*T[2]-s*T[1];o['Sy']=Sy;o['Gd']=(1-s*s*T[1]**2/(4*s*s*T[2]*Sy))
        o['mT']=(o['RT']-1)*y/Sy;o['mP']=(o['RP']-1)/o['L0']
    return o
