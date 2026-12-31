"""Control: self-similar solutions h=k t+Phi(x), K=k^2, across K=1/3. Graded elements toward C (1-x=2^-j), so the rough term p^{K/(1-K)} is resolved.
Amplitude direction psi=h: response q=d log mu_C under the linear flow in the label frame; eigenvalues with positive real part; nonlinear retained fraction. usage family.py [J k]"""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','4'); sys.dont_write_bytecode=True
import numpy as np; from scipy.integrate import solve_ivp; from scipy.linalg import expm
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../ladder']; import full
class E(full.S):
    """same operators as full.S on arbitrary breakpoints in x, last node x=1=C"""
    def __init__(s,br,k):
        ne=len(br)-1; s.nx=nx=ne*(k-1)+1; j=np.arange(k); s.z=z=(1-np.cos(np.pi*j/(k-1)))/2; w=np.ones(k); w[0]=w[-1]=.5; s.bw=w*(-1.)**j
        d=z[:,None]-z+np.eye(k); De=s.bw/s.bw[:,None]/d; np.fill_diagonal(De,0); np.fill_diagonal(De,-De.sum(1)); q,g=np.polynomial.legendre.leggauss(k); q=(1+q)/2; g=g/2
        s.D=np.zeros((nx,nx)); s.DL=np.zeros((nx,nx)); s.I=np.zeros((nx,nx)); s.del_=np.zeros(nx); acc=np.zeros(nx)      # br = distance 1-x at the breakpoints, decreasing, br[0]=1
        for e in range(ne):
            i0=e*(k-1); sl=slice(i0,i0+k); L=br[e]-br[e+1]; s.del_[sl]=br[e]-L*z; s.del_[i0+k-1]=br[e+1]; s.D[sl,:]=0; s.D[sl,sl]=De/L; s.DL[i0+1:i0+k,sl]=De[1:]/L
            for m in range(1,k): r=np.zeros(nx); r[sl]=(g*z[m]*L)@s.ev1(z[m]*q); s.I[i0+m]=acc+r
            acc=s.I[i0+k-1].copy()
        s.x=1-s.del_; s.x[0]=0; s.xi=np.r_[0,1/s.x[1:]]; s.A=s.I*s.xi[:,None]; s.A[0,0]=1; s.AC=s.I[-1]; s.eC=np.eye(nx)[-1]; s.I1=s.I-s.AC; s.DL[0]=s.D[0]
def state(K,s):
    """profile h-h(0) of the self-similar solution at the nodes; also its values of theta, g/gb on C"""
    k=np.sqrt(K); y0=1e-3
    def f(_,Y): y,h,ph,g,b=Y; th=h-ph; d=.5*b-y; n=k-(g-b)*th/(2*y); return [d,n,d*th/y,d*g*th*th/y,d*(g-b)/y]
    z=solve_ivp(f,(0,45/(1-K)),[y0,2*k*y0,k*y0,1+k*k*y0**2/2,1+k*k*y0**2/6],method='DOP853',rtol=1e-13,atol=1e-15,dense_output=True); yC=z.y[0,-1]; y=z.y[0]; j=np.r_[True,np.diff(y)>0]
    from scipy.optimize import brentq
    h=np.array([0. if d==1 else (z.y[1,-1] if d==0 else (2*k*yC*(1-d) if yC*(1-d)<y0 else z.sol(brentq(lambda t:z.sol(t)[0]-yC*(1-d),0,45/(1-K),xtol=1e-13))[1])) for d in s.del_]); return h,z.y[3,-1]/z.y[4,-1]-1
if __name__=='__main__':
    J,kk=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>1 else (26,8); s=E(np.r_[1.,.75,2.**-np.arange(1,J+1),0.],kk); print('nx',s.nx,'innermost element 2^-%d'%J)
    dt=.1; nT=150
    for K in (.15,.2,.25,.3,1/3,.36,.4,.45,.5,.5761341,.65):
        h,aC=state(K,s); r,L=s.rhs(h[None],True); L=L[0]; res=abs(r[0]-np.sqrt(K))[:-1].max(); P=expm(L*dt); d=h.copy(); ep=1e-30; q=[]; c=[]
        for i in range(nT+1):
            G=s.fields((h+1j*ep*d)[None])[1][0]@s.eC; q.append((G.imag/ep)/(G.real*(G.real-1))); c.append(d[0]); d=P@d
        q=np.array(q); g=lambda t:np.log(abs(q[int(t/dt)+5]/q[int(t/dt)-5]))/(10*dt)
        # remove the coordinate shift: (d/dt-(1-K)) q, then its rate; also remove the constant part
        p=q[1:]-np.exp((1-K)*dt)*q[:-1]; gp=lambda t:np.log(abs(p[int(t/dt)+5]/p[int(t/dt)-5]))/(10*dt)
        w=np.linalg.eigvals(L); w=w[(w.real>.02)&(abs(w.imag)<1e-6)].real
        print('K %.4f a_C %.5f residual %.0e | q(0) %.3f gain per 1.7228: %.3f (coordinate mode %.3f) | rate of q at t=2,5,9,13: %s | after removal of the coordinate mode: %s sign %+d | real eigenvalues>0: %s (1-K=%.4f)'%(K,aC,res,q[0],q[17]/q[0],np.exp((1-K)*1.7228),' '.join('%.4f'%g(t) for t in(2,5,9,13)),' '.join('%.4f'%gp(t) for t in(2,5,9,13)),np.sign(p[100]*q[0]),np.round(np.sort(w)[::-1][:5],4),1-K),flush=True)
