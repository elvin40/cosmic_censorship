"""Third referee: formulas of PLATEAU_ASYMPTOTICS written from the text of the report (not from its code).
Frozen core: ODE (1.4). Operator in y=log X from my own derivation: psi(s,X), area radius fixed, psi_s=(W-1+g)X psi_X+aW tau+W theta(1+a)m+V beta; P=psi_X:
 A P=(W-1+g)X P_X+(2aW-1)P+X^-2 W X{3[(1+a)th^2-a]tau+(1+a)(2sig-3th+th^3)m}+V_X beta. Grid: uniform in u=asinh(2X), difference operators of ../review_quadratic_cones/flow.py (referee code)."""
import os,sys; sys.dont_write_bytecode=True; os.environ.setdefault('OMP_NUM_THREADS','3'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','3')
D0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D0+'/../review_quadratic_chain',D0+'/../review_quadratic_cones']
import numpy as np; from scipy.integrate import solve_ivp; from scipy.special import airy,ai_zeros; from scipy.linalg import eig,lu_factor,lu_solve
from scipy.optimize import brentq
import flow
le=lambda g:1-2*g+2*np.sqrt(3*g); ze=lambda g:np.sqrt(3/g)-1; dze=lambda g:-.5*np.sqrt(3)*g**-1.5; l2=lambda g:6*(g/3)**1.5
AZ=-ai_zeros(60)[0]; APZ=airy(-AZ)[1]
def core(g,X):
    """th,a,W,sig on X (X[0] may be 0). State: th/X, a/X^2, log(XW)"""
    s=1+g; y0=np.log(1e-5); c=s/(1-g)
    def f(y,q):
        th,a,lb=q; W=np.exp(lb-y); sg=(s-a*W*th)/(W-1+g); return sg-th,(1+a)*(th*th-a),a
    x0=1e-5; r=solve_ivp(f,(y0,np.log(X[-1])+.01),[c*x0/2,c*c*x0*x0/12,np.log(1-g)],method='LSODA',rtol=1e-11,atol=1e-16,dense_output=True); Y=np.log(np.maximum(X,x0)); th,a,lb=r.sol(Y); W=np.exp(lb-Y); sg=(s-a*W*th)/(W-1+g); return th,a,W,sg
class Frozen:
    def __init__(s,N=520,umax=9.):
        s.N=N; s.u=np.linspace(0,umax,N); s.X=np.sinh(s.u)/2; s.Xu=np.cosh(s.u)/2; Dp,Dm,C=flow.ops(N); h=s.u[1]; s.Dp,s.Dm,s.C=Dp/h,Dm/h,C*h; s.q=s.C[-1]*s.Xu; s.memo={}
    def op(s,g,gp):
        X=s.X; xi=np.r_[0,1/X[1:]]; th,a,W,sg=core(g,X); th[0]=a[0]=sg[0]=0; be=X*W; be[0]=1-g; Cx=s.C*s.Xu   # be=XW
        d=lambda f:(s.Dp@f+s.Dm@f)/2/s.Xu; tau=xi[:,None]*Cx*X; m=np.where(be>0,xi/be,0)[:,None]*(Cx@((2*th*be)[:,None]*tau)); bt=Cx@(((1+a)*xi)[:,None]*m); hx=np.r_[(1+g)/(1-g),sg[1:]/X[1:]]; V=be*hx+a*be*xi*th; Vx=d(V)
        A=(be*xi*xi)[:,None]*((3*((1+a)*th**2-a))[:,None]*tau+((1+a)*(2*sg-3*th+th**3))[:,None]*m)+Vx[:,None]*bt
        cs=be-(1-g)*X; A+=(cs/s.Xu)[:,None]*s.Dp; i=np.arange(s.N); A[i,i]+=2*a*be*xi-1-gp*dze(g)*.5*np.log1p(X*X); return A
    def modes(s,g,gp):
        """leading eigenvalue, direct function R (values), functional L (density in X), both 1 at X=1"""
        key=(round(g,6),round(gp,6))
        if key not in s.memo:
            A=s.op(g,gp)[:-1,:-1]; w=np.linalg.eigvals(A); w=w[np.argmax(w.real)].real; F=lu_factor(A-(w+1e-7)*np.eye(s.N-1)); r=np.ones(s.N-1); l=r.copy()
            for _ in range(4): r=lu_solve(F,r); r/=abs(r).max(); l=lu_solve(F,l,trans=1); l/=abs(l).max()
            L=np.r_[l,0]; R=np.r_[r,0]; d=L/s.q; j=np.argmin(abs(s.X-1)); d=np.where(s.X<.05,np.interp(.05,s.X,d)*s.X/.05,d); d[-6:]=np.interp(s.u[-6:],[s.u[-7],s.u[-1]],[d[-7],0]); s.memo[key]=(w,R/R[j],d/d[j],L/d[j])
        return s.memo[key]
def scat(g,lam=None,y1=30.):
    """wall delta from the grid-free ODE: unknowns P e^{-(z-1)y}, I1=int P dX, I2=int I1.., via moments: xtau=int X P, m=(1/(X be))int 2 th be tau, bt=int(1+a)m dy"""
    z=ze(g); lam=le(g) if lam is None else lam; s=1+g; x0=1e-4; c=s/(1-g)
    def rhs(y,q):
        th,a,lb,P,I,M,bt=q; X=np.exp(y); W=np.exp(lb-y); G=W-1+g; sg=(s-a*W*th)/G; ay=(1+a)*(th*th-a); Wy=W*(a-1); ty=sg-th; sy=-(ay*W*th+a*Wy*th+a*W*ty)/G-sg*Wy/G; XVx=Wy*(sg+a*th)+W*(sy+ay*th+a*ty)
        # scaled: P=p X^(1-z); I=int X p dX *X^(-1-z) -> tau=I X^z ; M: m=M X^z ; bt*X^z
        K=W*(3*((1+a)*th*th-a)*I+(1+a)*(2*sg-3*th+th**3)*M)+XVx*bt
        return [ty,ay,a,((lam+1-2*a*W)*P-K)/G-(z-1)*P,P-(1+z)*I,2*th*I-(1+a)*M-z*M,(1+a)*M-z*bt]
    f=x0**(1-z); q0=[c*x0/2,c*c*x0*x0/12,np.log(1-g),1,.5,c*x0/6,c*x0/12]   # p=1 near 0: tau=X/2 -> I=.5 (scaled by X^(1-z))
    r=solve_ivp(rhs,(np.log(x0),y1),q0,method='LSODA',rtol=1e-11,atol=1e-14,dense_output=True); p=r.sol(np.array([y1-8,y1]))[3]; A=(p[1]-p[0])/8; return y1-p[1]/A
def robin(kd):
    """a with kappa Ai'(-a)=-Ai(-a)/delta, kd=kappa*delta<0 : Ai'(-a)|kd|=Ai(-a)"""
    return brentq(lambda a:airy(-a)[1]*abs(kd)-airy(-a)[0],1.0188,2.3381)
if __name__=='__main__':
    Fz=Frozen(); print('largest log X',np.log(Fz.X[-1]))
    for g in (.10,.145,.17,.20,.25,.30,.40,.50,.60): print('g %.3f delta %.3f'%(g,scat(g)),flush=True)
    for g,gp in ((.5,-.04),(.4,-.04),(.3,-.04),(.25,-.05),(.2,-.06),(.4,-.02),(.4,-.01)):
        k=np.cbrt(2*gp*dze(g)/l2(g)); w=Fz.modes(g,gp)[0]; w2=Frozen(360,9.).modes(g,gp)[0]; d=scat(g); print('g %.2f gp %.3f eigenvalue %.4f (coarse grid %.4f) | (1.7) Robin %.4f Dirichlet %.4f | effective a %.3f, Robin a %.3f, kappa %.2f'%(g,gp,w,w2,le(g)-robin(k*d)*l2(g)/2*k*k,le(g)-2.3381*l2(g)/2*k*k,(le(g)-w)/(l2(g)/2*k*k),robin(k*d),k),flush=True)
