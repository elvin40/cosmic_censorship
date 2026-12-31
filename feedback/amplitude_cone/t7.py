"""Checks on n=0..7 with the exact Bondi linear flow L (frame t, x): q=2E=int[Z X_x^2/xi_x+Z_x X^2]dx obeys dq/dt=2q-2Z_c(X_c'-X_c)^2, X=dphi-dm/(r^2A), X'=X[Lf] (self-similar background).
Then inertia of -E on polynomials, and variational lower bounds for the first rate."""
from ac import *; from t5 import bode,ZK; from t3 import Dn
def Xmap(o,h,Y):
    """matrix f->X at the points Y (r_c=1), and Z"""
    f=fields(o,h); hu=hu_(o,h); ev=o.ev(np.eye(o.N),Y); e=lambda v:ev@v; P,Gb,Gg,Pr=e(o.A@hu),e(f['gb']),e(f['g']),e(f['b'])
    dg=f['g'][:,None]*(o.J@(2*f['th'][:,None]*o.B)); dgb=o.A@dg; dmu=-(dgb/f['g'][:,None]-(f['gb']/f['g']**2)[:,None]*dg)
    A=(Gb*Pr-P)/Gg; return ev@o.A-(ev@dmu)/(2*Y*A)[:,None],(Y*(Gb*Pr/P-1))**2
if __name__=='__main__':
    for n in range(8):
        K=ZK[n]; q=1-K
        for M,dg in ((80,6),(80,8),(80,10)):
            o=Ops(M); h,b=bode(K,o); T,Mm,S,f=ops(o,h); L=T+Mm; XQ,Z=Xmap(o,h,YQ); Xc,Zc=Xmap(o,h,np.array([1.])); xix=1/(2*q*YQ*b['p'])
            nf=48; C=np.polynomial.chebyshev.chebvander(2*YQ-1,nf); W_=(YQ**2*np.sqrt(WQ))[:,None]; pin=np.linalg.pinv(W_*C)*W_.T; dC=2*np.polynomial.chebyshev.chebval(2*YQ-1,np.polynomial.chebyshev.chebder(np.eye(nf+1),axis=0)).T; DX=lambda F:dC@(pin@F); Zx=DX(Z)
            V=np.polynomial.chebyshev.chebvander(2*o.x-1,dg); X=XQ@V; XL=XQ@(L@V); c1=(WQ*Z/xix)[:,None]; c2=(WQ*Zx)[:,None]
            Q=(DX(X)).T@(c1*DX(X))+X.T@(c2*X); Q1=DX(X).T@(c1*DX(XL))+X.T@(c2*XL); Q1=Q1+Q1.T; F=((Xc@L@V)-(Xc@V))[0]; R=Q1-2*Q+2*Zc[0]*np.outer(F,F)
            B=DX(X).T@(c1*DX(X))+X.T@((WQ*Z*xix)[:,None]*X); B+=np.outer((Xc@V)[0],(Xc@V)[0])*Zc[0]; w,U=np.linalg.eigh(B); ok=w>1e-9*w[-1]; U=U[:,ok]/np.sqrt(w[ok]); ev=np.linalg.eigvalsh(U.T@Q@U)
            hc=h-h[0]; Xh=XQ@hc; c=-(c2[:,0]*Xh).sum()/c2.sum(); a=(c1[:,0]*DX(Xh)**2).sum()+(c2[:,0]*(Xh+c)**2).sum()
            print('n %d M %d deg %d: identity error %.1e (size %.1e) | relative eigenvalues of 2E, negative: %s smallest positive %.4f | 2E(amplitude+const)=%+.5f'%(n,M,dg,abs(U.T@R@U).max(),abs(U.T@Q1@U).max(),np.round(ev[ev<-1e-6],4),ev[ev>1e-6][0],a),flush=True)
        # variational lower bound: f=e^{b(xi-x0)} below x0, e^{-nu(xi-x0)} above; lambda-1>=sqrt(-Q/int G^2f^2)
        if n:
            from scipy.optimize import minimize
            xi=np.linspace(1e-3,60,60001); xx=b['xi']; g=np.interp(xi,xx,b['G'],right=b['Ginf']); g2=g*g; d2=np.gradient(g2,xi); dx=xi[1]-xi[0]
            def ray(z):
                bb,x0,nu=z; f=np.where(xi<x0,np.exp(bb*(xi-x0)),np.exp(-nu*(xi-x0))); fp=np.where(xi<x0,bb,-nu)*f; tail=0; return ((g2*fp**2+d2*f*f).sum())/((g2*f*f).sum())
            r=min((minimize(ray,[.5,x0,.2],method='Nelder-Mead') for x0 in (1.5,2.5,4)),key=lambda r:r.fun); print('   trial function b=%.2f xi0=%.2f nu=%.2f gives lambda>=%.4f'%(*r.x,1+np.sqrt(max(0,-r.fun))))
