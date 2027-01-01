"""Variant of Frozen.op with V_x from the ODE (no numerical differentiation), for long grids."""
from myforms import *
class FrozenX(Frozen):
    def op(s,g,gp):
        X=s.X; xi=np.r_[0,1/X[1:]]; th,a,W,sg=core(g,X); ay=(1+a)*(th*th-a); Wy=W*(a-1); G=W-1+g; sy=-(ay*W*th+a*Wy*th+a*W*(sg-th))/G-sg*Wy/G; Vx=(Wy*(sg+a*th)+W*(sy+ay*th+a*(sg-th)))*xi; th[0]=a[0]=0; sg[0]=0; be=X*W; be[0]=1-g; j=np.log(np.maximum(X,1e-9))>14; Vx[j]=0; Vx[0]=Vx[1]
        q=2*sg-3*th+th**3; r=(1+a)*th**2-a; Cx=s.C*s.Xu; tau=xi[:,None]*Cx*X; m=(xi/be)[:,None]*(Cx@((2*th*be)[:,None]*tau)); bt=Cx@(((1+a)*xi)[:,None]*m); A=(be*xi*xi)[:,None]*((3*r)[:,None]*tau+((1+a)*q)[:,None]*m)+Vx[:,None]*bt
        A+=((be-(1-g)*X)/s.Xu)[:,None]*s.Dp; i=np.arange(s.N); A[i,i]+=2*a*be*xi-1-gp*dze(g)*.5*np.log1p(X*X); return A
    def scaled(s,g):
        """similarity transform with (1+X^2)^((z-1)/2): all solutions near the edge are bounded"""
        d=(1+s.X**2)**((ze(g)-1)/2); A=s.op(g,0.); return (A*d[None]/d[:,None])[:-1,:-1],d[:-1]
