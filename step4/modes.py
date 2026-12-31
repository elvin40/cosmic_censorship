"""Nonspherical (l >= 2) growth rates on self-similar Einstein-scalar interiors, Ric = 2 dphi dphi.
Bondi gauge, x = r/(-u), phi = chi(x) - k log(-u). Every perturbation (dimensionless part) ~ (-u)^(-lam).
polar: two unknowns P (scalar), Q (shear) plus hypersurface variables B, UU, N (equations checked in check_eqs.py).
axial: Regge-Wheeler type equation for Psi = (-u)^(1-lam) F(x).
Regularity: polynomials on [0, x_c], so modes are smooth across the past cone x = x_c.
Floating point only."""
import numpy as np, scipy.linalg as sl
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numpy.polynomial import chebyshev as C, legendre as Lg

def background(K):
    k=np.sqrt(K); x0=1e-5
    def rhs(l,Y):
        x,th,g,gb=Y; d=gb/2-x
        return [d, k-(g-gb)*th/(2*x)-th/x*d, g*th**2/x*d, (g-gb)/x*d]
    s=solve_ivp(rhs,(0,60),[x0,k*x0,1+K*x0**2/2,1+K*x0**2/6],method='DOP853',rtol=1e-13,atol=1e-16,dense_output=True)
    return s, s.y[0,-1]

def setup(K,N):
    if K==0:
        xc=.5; g=gb=lambda x:np.ones_like(x); tau=lambda x:0*x
        val=lambda x:(0*x,1+0*x,1+0*x)
    else:
        s,xc=background(K)
        def val(x):
            out=[]
            for xi in np.atleast_1d(x):
                l=60. if xi>=xc*(1-1e-15) else brentq(lambda l:s.sol(l)[0]-xi,0,60,xtol=1e-14)
                y=s.sol(l); out.append((y[1]/xi,y[2],y[3]))
            return np.array(out).T
    # Radau-type Chebyshev nodes: include y=1, exclude y=-1 (the center)
    y=np.cos(2*np.pi*np.arange(N)/(2*N-1)); x=xc*(y+1)/2
    VT=C.chebvander(y,N-1); inv=np.linalg.inv(VT)
    D=C.chebval(y,C.chebder(np.eye(N))).T@inv*2/xc
    tq,wq=Lg.leggauss(N+20); tq=(tq+1)/2; wq=wq/2
    def I(m):  # x^-m int_0^x s^(m-1) f ds
        return sum(w*t**(m-1)*C.chebvander(2*x*t/xc-1,N-1) for t,w in zip(tq,wq))@inv
    tau,g,gb=val(x)
    return x,xc,D,I,tau,g,gb

def polar(K,l,N,S=None):
    x,xc,D,I,tau,g,gb=S or setup(K,N); n=len(x); d=np.diag; Id=np.eye(n); L=l*(l+1)
    E=lambda a:a*Id+d(x)@D
    Z=np.zeros((n,n)); P=np.hstack([Id,Z]); Q=np.hstack([Z,Id])
    B=I(l+1)@d(tau)@E(l)@P
    R=2*d(x)@E(l-1)@B-(1-L/2)*E(l)@Q+4*d(x*tau)@P
    U=I(l-1)@d(g)@I(l+2)@R
    Nn=I(l+1)@(d((2+L)*g*x)@B+L*(L-2)/4*d(g)@Q-L/2*E(l+3)@U)
    KK=E(l+1); ga=(gb-1)/x; Ga=(g-1)/x
    p=((2*l+2)*D+d(x)@D@D+E(l+2)@d(ga)@E(l)-L*d(Ga))@P+E(l+2)@d(tau)@Nn+L*d(tau)@U
    q=d(1/x)@(.5*KK@d(gb)@E(l)@Q+2*d(g*x)@B-KK@U)
    Ki=np.linalg.inv(KK)
    A=np.vstack([Ki@(p/2-E(l)@KK@P),Ki@(q-E(l)@KK@Q)])
    return sl.eigvals(A)

def axial(K,l,N,S=None):
    x,xc,D,I,tau,g,gb=S or setup(K,N); n=len(x); d=np.diag; Id=np.eye(n); L=l*(l+1); E=lambda a:a*Id+d(x)@D
    # F = x^(l+1) G ; ((gb-2x)F')' + 2(1-lam)F' = g[L-3(1-gb/g)]F/x^2 , divided by x^l
    KK=E(l+1); ga=(gb-1)/x; Ga=(g-1)/x
    flat=(2*l+2)*D+d(x)@D@D
    # F'=x^l KK G ; ((gb-1)F')'=x^l (l+1+xD)(ga KK G)
    A=flat+E(l+1)@d(ga)@KK-d((L*(g-1)-3*(g-gb))/x)
    A=A-2*E(l)@KK      # -(2xF')'+2F' = -2x F''
    return sl.eigvals(np.linalg.solve(2*KK,A))

def top(w,m=5,cut=-30): 
    w=w[np.argsort(-w.real)]; return ' '.join(f'{z.real:+.4f}{z.imag:+.3f}i' if abs(z.imag)>1e-6 else f'{z.real:+.4f}' for z in w[:m])
if __name__=='__main__':
    # check: flat space, smooth homogeneous solutions have rate -l, -l-1, ...
    for l in (2,3):
        w=np.sort(polar(0,l,12).real)[::-1]; a=np.sort(axial(0,l,12).real)[::-1]
        print('flat',l,w[:4],a[:3])
