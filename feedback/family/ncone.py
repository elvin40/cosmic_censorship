"""Generators of N for c'<c*: H=4D q p_r-4F p_r^2+|p-qB-p_r W|^2=0, start on the equator (exact q=0 solution), run outward (past) to the pole.
Near the pole x=a+b/r+..., N smooth there iff b(a) (homogeneous of degree 3) is a cubic polynomial: Fourier modes 1,3 only."""
import numpy as np, sys, warnings; warnings.filterwarnings('ignore')
from scipy.integrate import solve_ivp
from trap import cones
J=np.array([[0,-1.],[1,0]])
def equator(ep,cc):
    k,Am,Ap=cones(ep,cc); M=np.diag([ep+cc,ep-cc]); C=Ap+J@M
    f=lambda X:(X@Ap*X).sum(1)**2+(X@M*X).sum(1)**2+(-4*((ep+cc)*X[:,0]**3/3+(ep-cc)*X[:,0]*X[:,1]**2))*(X@C.T)[:,1]
    X=np.random.default_rng(0).normal(size=(12,2)); mon=lambda X:np.stack([X[:,0]**(4-j)*X[:,1]**j for j in range(5)],1)
    dm=lambda X,V:np.stack([(4-j)*X[:,0]**(3-j if j<4 else 0)*X[:,1]**j*V[:,0]+(j*X[:,0]**(4-j)*X[:,1]**(j-1)*V[:,1] if j else 0) for j in range(5)],1)
    T=np.linalg.lstsq(dm(X,X@C.T),-f(X),rcond=None); return Ap,M,C,T[0]
def rhs(ep,cc):
    l1,l2=ep+cc,ep-cc
    def f(t,Y):
        r,x,y,s,pr,px,py,q=Y; S=l1*x*x+l2*y*y; Sx,Sy=2*l1*x,2*l2*y; D=r*r+S*S; F=r+ep*S; B=-4*(l1*x**3/3+l2*x*y*y)
        u=px+pr*Sy; v=py-q*B-pr*Sx
        dH=np.array([4*D*q-8*F*pr+2*u*Sy-2*v*Sx,2*u,2*v,4*D*pr-2*v*B])
        Bx=-4*(l1*x*x+l2*y*y); By=-8*l2*x*y
        Hr=8*r*q*pr-4*pr*pr; Hx=8*S*Sx*q*pr-4*ep*Sx*pr*pr+2*v*(-q*Bx-pr*2*l1); Hy=8*S*Sy*q*pr-4*ep*Sy*pr*pr+2*u*pr*2*l2-2*v*q*By
        g=np.r_[dH,-Hr,-Hx,-Hy,0.]; return g/(abs(dH[0])/abs(r)+np.hypot(dH[1],dH[2])/np.hypot(x,y))
    return f
def gen(ep,cc,phi,sgn,delta,eq,tend=60):
    Ap,M,C,T=eq; x=np.array([np.cos(phi),np.sin(phi)]); r=x@Ap@x; x=x/np.sqrt(r); r=1.
    s=sum(T[j]*x[0]**(4-j)*x[1]**j for j in range(5)); pr=-1.; p=-pr*2*Ap@x
    # solve null constraint for pr at given q
    q=sgn*delta; S=x@M@x; D=r+S*S; F=r+ep*S; B=np.array([0,-4*((ep+cc)*x[0]**3/3+(ep-cc)*x[0]*x[1]**2)]); W=J@(2*M@x)
    for _ in range(20):
        z=p-q*B-pr*W; H=4*D*q*pr-4*F*pr*pr+z@z; pr-=H/(4*D*q-8*F*pr-2*z@W)
    R=1e7*delta**(-2/3.)
    ev=lambda t,Y:Y[0]-R; ev.terminal=True
    return solve_ivp(rhs(ep,cc),[0,400],np.r_[r,x,s,pr,p,q],method='DOP853',rtol=1e-12,atol=1e-30,events=ev,dense_output=True)
def ab(sol,R):
    # fit x=a+b/r+c/r^2+d/r^3 at r in [R/400,R] of the asymptotic part
    t1=sol.t[-1]; ts=np.linspace(0,t1,60000); Y=sol.sol(ts); r=Y[0]; x=Y[1:3]
    A=np.hypot(*x[:,-1]); lo=30*A*A; m=(r>lo)&(r<3000*lo); w=A*A/r[m]; V=np.stack([w**j for j in range(7)],1); co=np.linalg.lstsq(V,x[:,m].T/A,rcond=None)[0]
    return co[0]*A,co[1]*A**3, np.abs(V@co-x[:,m].T/A).max()
if __name__=='__main__':
    ep,cc=float(sys.argv[1]),float(sys.argv[2]); eq=equator(ep,cc); n=int(sys.argv[3]); print('eps',ep,'c',cc,'k',cones(ep,cc)[0])
    for delta in (1e-4,1e-6):
      for sgn in (1,-1):
        out=[]
        for phi in np.arange(n)*2*np.pi/n:
            s=gen(ep,cc,phi,sgn,delta,eq)
            if s.status!=1: print('fail',phi,s.status,s.y[0,-1]); break
            a,b,e=ab(s,0); out.append((np.arctan2(a[1],a[0]),(b[0]+1j*b[1])/np.hypot(*a)**3,e))
        if len(out)<n: continue
        o=np.array([(q[0],q[1].real,q[1].imag,q[2]) for q in out]); th=o[:,0]; be=o[:,1]+1j*o[:,2]
        ms=np.arange(-13,14,2); V=np.exp(1j*np.outer(th,ms)); cf,res,rk,sv=np.linalg.lstsq(V,be,rcond=None)
        print('delta',delta,'pole',sgn,'fiterr',o[:,3].max(),'cond',sv[0]/sv[-1],'residual',np.abs(V@cf-be).max()); print('   ',' '.join(f'{m}:{abs(z):.2e}' for m,z in zip(ms,cf)),flush=True)
