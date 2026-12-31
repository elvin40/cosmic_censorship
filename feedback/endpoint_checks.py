"""Float checks of two closed formulas: F(-1) = -k^2 (1+kappa) 2 k lam0 c / a^2 and lim_{sigma->inf} D = A_inf (FEEDBACK.md 3.3)."""
import sys,numpy as np
sys.path.insert(0,'<repo>/k_selfsimilar'); sys.dont_write_bytecode=True
from kss import Background,linmat,bg_rhs,center_solutions,galg
from scipy.integrate import solve_ivp
for k2 in (0.02,0.1,0.2,0.3,0.33):
    bg=Background(k2,tm=0.02 if k2<.05 else .1);k,q,kap=bg.k,bg.q,bg.kap;x0=0.4;l0=np.log(1-x0)
    # rhs of qθA = -g(1-q rho)A from x~0
    def F(l,Y):
        R,R1,P1,Ph=Y[:4]; return np.r_[bg_rhs(k,R,R1,P1),P1,galg(k,R,R1,P1)*(1-q*R1/R)/q]
    a=bg.Rc[1]
    n=np.arange(bg.Nc+1)
    def bgx(x):
        pw=x**n; return [bg.Rc@pw,(x-1)*((bg.Rc[1:]*n[1:])@pw[:-1]),(x-1)*(bg.Fc@pw),np.append(0,bg.Fc[:-1]/n[1:])@pw+bg.Phc]
    te=1e-7; Y=solve_ivp(F,[np.log(1-1e-4),np.log(te)],np.r_[bgx(1e-4),0],method='LSODA',rtol=1e-10,atol=1e-15).y[:,-1]
    Ainf=np.exp(-Y[4])*te**kap
    sig=-1+1e-6; y=center_solutions(bg,np.array([sig],complex))[0].real
    def f(l,Y):
        yy=Y[4:].reshape(5,2);A0,A1=linmat(k,*Y[:4]);return np.r_[bg_rhs(k,*Y[:3]),Y[2],((A0+sig*A1)@yy).ravel()]
    for te in (1e-3,1e-4,1e-5):
        Y=solve_ivp(f,[l0,np.log(te)],np.r_[bgx(x0),y.ravel()],method='DOP853',rtol=1e-13,atol=1e-18).y[:,-1]
        r,r1,W,W1,m=Y[4:].reshape(5,2);rho=Y[1]/Y[0];
        a1=-Y[1]/te*0+(-rho/te)*(k2*(2+k2+sig)*r+2*k*(1+k2)*W)/(k2-sig)   # outgoing slope with the constraint used
        be=(r1-a1*te)/te; ga=((W1-r1/k)-rho*(-k2*W-(-(1+sig)*a1/(-rho/te))/k)/(q+sig))/te**(1+kap)
        D=be[0]*ga[1]-be[1]*ga[0]
        print(f'te={te:g} k2={k2} A_inf={Ainf:.5f}  D(-1) numeric={D:.5f} formula={(1+kap)*2*k*(-bg.r1)*bg.c/a**2:.5f}')
