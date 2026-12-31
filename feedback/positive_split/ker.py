"""Generator of the linearized flow for p=d_x(delta h), label of the center (fixed central time, fixed radius), as a kernel operator:
 p_t=(B-x)p_x+(2aB/x-1)p+(B/x^2)int_0^x k p dw,  k=(w/x)[3((1+a)theta^2-a)+c2 mh+Q Mh]   (CONE_FROM_EQUATION (1.1)).
Bg(name) loads a stored background read-only. ops(i+frac) returns the matrices on the nodes: T (transport + zeroth order), K (full memory), Km (minimal negative part, >=0), Kmu (3a w/x, the 2m/r term), J (independent: full Jacobian conjugated with d_x)."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','3'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','3'); sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D]
import numpy as np, state; from scipy.interpolate import CubicSpline
state.D=D
GR=state.GR; GR.update(s5B=(1000,52,14,.003),s4C=(700,40,14,.008),d32B=(500,34,14,.03),d21B=(400,34,14,.04),d31B=(400,34,14,.04),d41B=(400,34,14,.04)); GR['../../center_tools/st/s1B']=(200,20,14,.05); GR['../../center_tools/st/s1A']=(100,14,12,.08)
AL=dict(s1B='../../center_tools/st/s1B',s1A='../../center_tools/st/s1A')
class Quad:
    """quadrature points between consecutive nodes (3 Gauss points each); kernels are evaluated there"""
    def __init__(q,o,g=3):
        q.o=o; x=o.x; z,w=np.polynomial.legendre.leggauss(g); d=np.diff(x); q.w=(x[:-1,None]+d[:,None]*(1+z)/2).ravel(); q.g=(d[:,None]*w/2).ravel(); q.E=o.ev(q.w); q.n=len(x); q.gg=g
        q.M=(np.arange(q.n)[:,None]*g>np.arange(len(q.w))[None])           # row i integrates the points below x_i
        q.y=np.concatenate([x[1:],q.w]); q.s=np.argsort(q.y); q.inv=np.argsort(q.s); q.ly=np.log(q.y[q.s])
    def kern(q,h):
        """k~=(x/w)k at (nodes 1.., quadrature points) and the fields"""
        o=q.o; x=o.x; th,G,B=(f[0] for f in o.fields(h[None])); a=G/B-1; hx=o.D@h; V=B*hx+(G-B)*th*o.xi; Vx=o.D@V; I=o.I@(2*th*B*o.xi); f=np.vstack([a,B,I]); F=np.hstack([f[:,1:],f@q.E.T])[:,q.s]; y=q.y[q.s]
        g=(1+F[0])/(y*F[1]); P1=CubicSpline(q.ly,g*F[2]).antiderivative()(q.ly)[q.inv]; P0=CubicSpline(q.ly,g).antiderivative()(q.ly)[q.inv]; n=q.n-1; Iw=(q.E@I)[None]; X=x[1:,None]
        mh=(I[1:,None]-Iw)/B[1:,None]; Mh=X*((P1[:n,None]-P1[None,n:])-Iw*(P0[:n,None]-P0[None,n:])); c1=3*((1+a)*th**2-a); c2=(1+a)*(2*x*hx-3*th+th**3); Q=x*x/B*Vx
        k=c1[1:,None]+c2[1:,None]*mh+Q[1:,None]*Mh; return k*q.M[1:],dict(th=th,a=a,B=B,V=V,Vx=Vx,hx=hx,c1=c1,mu=a/(1+a))
    def mat(q,k,f):
        """operator (B/x^2) int (w/x) k~ p dw on the nodes"""
        x=q.o.x; R=np.zeros((q.n,q.n)); R[1:]=(f['B'][1:]/x[1:]**3)[:,None]*((k*(q.w*q.g))@q.E); return R
class Bg:
    def __init__(b,nm,**kw):
        b.nm=nm; b.c=c=state.get(AL.get(nm,nm),**kw); b.o=c.s.o; b.x=b.o.x; b.H=c.H; b.n=c.n; b.dt=c.H/c.n; b.q=Quad(b.o); b.rc=c.rc; b.sg0=c.sg0
    def ops(b,s,jac=False,want='full'):
        h=b.c.at(np.array([(s%b.n)/b.n]))[0]; k,f=b.q.kern(h); x=b.x; B,a=f['B'],f['a']; o=b.o; T=(B-x)[:,None]*np.where((B-x>=-1e-14*0)[:,None],o.D,o.DL)+np.diag(2*a*B*o.xi-1); r=dict(f=f,k=k,T=T,K=b.q.mat(k,f),Km=b.q.mat(np.maximum(-k,0),f))
        r['Kmu']=b.q.mat(3*a[1:,None]*b.q.M[1:],f)
        if jac:
            J=o.rhs(h[None],True)[1][0]; Ga=o.I@((2*f['th']*o.xi)[:,None]*(np.eye(b.q.n)-o.A)); G=B*(1+a); m=Ga-(o.A@(G[:,None]*Ga))/B[:,None]; b1=o.I[-1]@(((1+a)*o.xi)[:,None]*m); r['Jc']=J+np.outer(f['V'],b1); r['J']=o.D@r['Jc']@o.I
        return r
def cn(A,dt,Y): n=len(A); I=np.eye(n); return np.linalg.solve(I-dt/2*A,Y+dt/2*(A@Y))      # midpoint in time, trapezoidal in the operator, second order
