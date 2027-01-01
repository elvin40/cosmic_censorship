"""Local (one-time) asymptotic forms. Core frame X=x/rho_c, intrinsic clock ds=lam dt, frozen self-similar core of parameter g, slow variation gp=dg/ds:
(L_g + g X d_X - gp z_e'(g) omega(X)) S_R = Lam S_R, and its transpose for S_L (functional). z_e=sqrt(3/g)-1, omega=log(1+X^2)/2. Far from the core: X^(z_e-1) Ai, X^(-z_e) Ai.
Grid: elements of solution 7 (log X up to 7.8)."""
from common import *; from corefam import fields
class Loc:
    def __init__(s,nm='7',rho=4.2e-4):
        s.b=Bg(nm); s.rho=rho; s.X=s.b.x/rho; s.y=np.log(np.maximum(s.X,1e-300))
    def h0(s,g):
        """h=int sigma dy on the nodes (element integration of F'=sigma/X)"""
        y=np.maximum(s.y,-12.); sg=fields(g,y)[3]; hx=np.where(s.X>0,sg/np.maximum(s.X,1e-300),0)/s.rho; 
        if s.X[0]==0: hx[0]=(1+g)/(1-g)/s.rho
        return s.b.o.I@hx
    def op(s,g,gp):
        b=s.b; h=s.h0(g); b.at=lambda q:h[None]; f=b.f(0.); A=b.Lp(f); x=b.x; B=f['B']; A-=(B-x)[:,None]*np.where((B-x>=0)[:,None],b.o.D,b.o.DL); c=B-x+g*x; A+=c[:,None]*b.o.D; A-=np.diag(gp*(-.5*np.sqrt(3)*g**-1.5)*.5*np.log1p(s.X**2)); s.f=f; return A,c
    def modes(s,g,gp,n=1):
        A,c=s.op(g,gp); i=np.arange(len(s.X)-1)                 # zero inflow at the outer end
        w,V=np.linalg.eig(A[np.ix_(i,i)]); j=np.argsort(-w.real)[:n]; R=np.r_[V[:,j[0]].real,0]; w2,U=np.linalg.eig(A[np.ix_(i,i)].T); q=np.argmin(abs(w2-w[j[0]])); L=np.r_[U[:,q].real,0]; k=np.argmin(abs(s.X-1)); return w[j],R/R[k],L/L[k]*1.
lame=lambda g:1-2*g+2*np.sqrt(3*g)
def airy(g,gp,n=0):
    """derived quantities: edge rate, curvature lambda''=6(g/3)^1.5, kappa^3=2 gp z_e'/lambda'', Airy shift"""
    l2=6*(g/3)**1.5; zp=-.5*np.sqrt(3)*g**-1.5; kp=np.cbrt(2*gp*zp/l2); a=(2.338107,4.087949,5.520560)[n]; return lame(g)-a*kp**2*l2/2,kp
if __name__=='__main__':
    Lc=Loc(); print('grid N',Lc.b.N,'log X max %.2f'%np.log(Lc.X[-1]))
    for g,gp in ((.5,-.04),(.45,-.04),(.4,-.04),(.3,-.04),(.25,-.05),(.2,-.06),(.4,-.02),(.4,-.01)):
        w,R,L=Lc.modes(g,gp,4); l2=6*(g/3)**1.5; a,kp=airy(g,gp); print('g %.2f gp %.3f: eigenvalues %s ; edge %.4f, edge+Airy(wall at X=1) %.4f, kappa %.3f ; effective wall log X = %.3f'%(g,gp,np.round(w.real,4),lame(g),a,kp,(a-w[0].real)/(gp*(-.5*np.sqrt(3)*g**-1.5))),flush=True)
