"""Check on the k-family: stationarity, growth rate against kss.py, class constants, energy 2 int w^2 dxi."""
import sys; sys.path.insert(0,'../../k_selfsimilar')
from sim import *; import kss
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
def bg(k2,G):
    """h(xi) on the grid; far beyond the ODE range uses the cone series."""
    B=kss.Background(k2,tm=.05 if k2>.4 else min(.1,.8*k2+.004)); assert B.match_res<1e-9; k=B.k; tm=B.tm
    f=lambda l,y:[*kss.bg_rhs(k,y[0],y[1],y[2]),y[2]]
    s=solve_ivp(f,[np.log(1-B.xm),np.log(tm)],B.y0,method='DOP853',rtol=1e-12,atol=1e-14,dense_output=True)
    X,H=[],[]; n=np.arange(B.Nc+1)
    for x in np.linspace(0,B.xm,80)[:-1]:                                     # center series
        p=x**n; R=B.Rc@p; F=B.Fc@p; Rx=(B.Rc[1:]*n[1:])@p[:-1]; Ph=B.Phc+np.append(0,B.Fc[:-1]/n[1:])@p
        X.append(-np.log1p(-R)); H.append(Ph+R*F/Rx)
    for l in np.linspace(np.log(1-B.xm),np.log(tm),80)[:-1]:
        R,R1,P1,Ph=s.sol(l); X.append(-np.log1p(-R)); H.append(Ph+R*P1/R1)
    E,cR,cP=B.cone['E'],B.cone['R'],B.cone['Ph']; cR0=cR.copy(); cR0[0,0]=0
    for l in np.arange(np.log(tm),-G.xi[-1]-6,-0.1):
        t=np.exp(l); ev=lambda a:kss.ev2(a,t,B.kap); R=ev(cR)
        X.append(-np.log(-ev(cR0))); H.append(ev(cP)+R*ev(E*cP)/ev(E*cR))
    return CubicSpline(X,H)(G.xi),B
if __name__=='__main__':
    print('k2 | sup|h_t - k|, a-k2 | sup w/k, sup|w_xi|/k^3 | 2int w^2 -1, /k2 | growth of dA, sigma*+1 | both over 2k2 | A(T)/k2T')
    for k2 in (0.01,0.02,0.05,0.1,0.2,0.3,0.57613):
        k=np.sqrt(k2); G=Grid(min(12/k2,400)+40,0.05); h,B=bg(k2,G); f,a=G.rhs(h); w=G.D@h; c=G.xi<G.xi[-1]-5
        en=2*G.cum(w*w)[-1]+w[-1]**2/B.kap
        r=lambda s:kss.D(B,np.array([s-1]))[0].real
        try: lam=brentq(r,1.5*k2,2.6*k2,xtol=1e-11) if k2<.5 else brentq(r,1.03,1.1)
        except Exception as ex: lam=np.nan
        eta=np.exp(-((G.xi-1.)/.6)**2)*G.xi; T=min(2.5/k2,60); L=G.run(h+1j*EPS*eta,T,store=5)
        t=np.array([l[0] for l in L]); dA=np.array([l[1].imag for l in L])/EPS; A=np.array([l[1].real for l in L]); i=np.searchsorted(t,.8*T)
        gr=np.log(dA[-1]/dA[i])/(t[-1]-t[i])
        print('%.5f | %.1e %.1e | %.4f %.3f | %.5f %.3f | %.5f %.5f | %.4f %.4f | %.6f'%(k2,abs(f-k)[c].max(),a-k2,abs(w).max()/k,abs(G.D@w)[c].max()/k**3,en-1,(en-1)/k2,gr,lam,gr/2/k2,lam/2/k2,A[-1]/k2/T),flush=True)
