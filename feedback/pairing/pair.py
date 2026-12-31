"""Full (y,v) fields of the Bondi solution and checks of the identities of PAIRING.md. Labels: y = ray at the center, v = initial radius. Heun scheme of review_scan/dn.py, own implementation, all cones stored.
Data on initial cone: h0(v). Derivatives in s: central differences in log s."""
import sys,os,numpy as np,numba as nb
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../review_scan')
@nb.njit(cache=True,error_model='numpy')
def cone(v,h,K,i,N,R,P,LG,LB,kd,F):
    lam=np.exp(-K[i]);ec=lam;r=I=L=J=Q=0.;tp=qp=0.;gp=1.;lp=lam;hp=h[i];R[i]=0;P[i]=h[i];LG[i]=0;LB[i]=0;kd[i]=0;F[i]=0;mm=0.
    for j in range(i+1,N):
        d=v[j]-v[j-1];l=np.exp(-K[j]);dr=d*(l+lp)/2;r+=dr;I+=dr*(h[j]+hp)/2;p=I/r;t=h[j]-p;q=t*t/r;L+=dr*(q+qp)/2;g=np.exp(L);J+=dr*(g+gp)/2;Q+=dr*(t*t*g+tp*tp*gp)/2
        kd[j]=ec*Q/(r*r);F[j]=kd[j]*t;R[j]=r;P[j]=p;LG[j]=L;LB[j]=np.log(J/r);m=1-J/r/g
        if not m<=mm: mm=m
        lp=l;hp=h[j];tp=t;qp=q;gp=g
    return mm
@nb.njit(cache=True,error_model='numpy')
def evo(v,h0):
    """r,phi,log g,log gbar,K,h on all cones; row i = cone y=v_i"""
    N=len(v);A=np.zeros((6,N,N));h=h0.copy();K=np.zeros(N);a=np.zeros(N);b=np.zeros(N);c=np.zeros(N);e=np.zeros(N);T=np.zeros((4,N));mx=0.
    for i in range(N):
        A[4,i]=K;A[5,i]=h;m=cone(v,h,K,i,N,A[0,i],A[1,i],A[2,i],A[3,i],a,b);mx=max(mx,m)
        if not m<.9999: return A,m
        if i==N-1: break
        d=v[i+1]-v[i];hp=h.copy();Kp=K.copy()
        for j in range(i+1,N): hp[j]+=d*b[j];Kp[j]+=d*a[j]
        cone(v,hp,Kp,i+1,N,T[0],T[1],T[2],T[3],c,e)
        for j in range(i+1,N): h[j]+=d*(b[j]+e[j])/2;K[j]+=d*(a[j]+c[j])/2
    return A,mx
def trap(f,x): return float(np.sum((f[1:]+f[:-1])/2*np.diff(x)))
def D(f,x): return np.gradient(f,x,edge_order=2)
class S:
    """quantities q=(r,om,phi) and momenta on cones and on the last ray"""
    def __init__(s,v,h): s.v=v;s.A,s.mx=evo(v,h);assert s.mx<.9999,s.mx;s.Kc=np.diag(s.A[4]).copy();s.N=len(v)
    def cone(s,i):
        r,p,lg,lb,K,h=s.A[:,i,i:];v=s.v[i:];lam=np.exp(-K);om=.5*(np.log(4)+lg-K-s.Kc[i]);return np.array([r,om,p]),np.array([lam+r*D(om,v),r*lam,-r*(h-p)*lam])      # r^2 phi_v = r theta lam
    def ray(s):
        r,p,lg,lb,K,h=s.A[:,:,-1];om=.5*(np.log(4)+lg-K-s.Kc);ry=-np.exp(lb-s.Kc);return np.array([r,om,p]),np.array([ry+r*D(om,s.v),r*ry,-r*r*D(p,s.v)])
def dlt(fp,fm,e): return tuple((a-b)/(2*e) for a,b in zip(fp,fm))
def J(d1,d2): return (d1[1]*d2[0]-d2[1]*d1[0]).sum(0)
def scale(c): q,p=c;return np.array([q[0],np.ones_like(q[0]),0*q[0]]),np.array([p[0],2*p[1],2*p[2]])
