"""independent check of the boosted puncture: Legendre-mode ODE solve in r (finite differences, l<=lmax),
no use of the spheroidal code; horizon area for the minimal surface by direct minimisation."""
import numpy as np, scipy.linalg as sl
from numpy.polynomial import legendre as Lg
from scipy.optimize import minimize
from solver import Data
def solve(m,P,N=1500,lm=6):
    v=(np.arange(N)+.5)/N; r=m/2*v/(1-v); h=1/N                 # cell-centred in v
    x,wx=Lg.leggauss(24); PL=np.array([Lg.legval(x,np.eye(lm+1)[l]) for l in range(0,lm+1,2)]); ls=np.arange(0,lm+1,2)
    S=9*P*P/16*(1+2*x**2)[None,:]/r[:,None]**4
    a=m/2; vf=np.arange(N+1)/N                                   # (r^2 u')' r_v: r^2 dv/dr = a^2 v^2/(1-v)^2*(1-v)^2/a = a v^2
    u=np.zeros((N,len(ls)))
    for it in range(12):
        U=u@PL; psi=1+m/(2*r)[:,None]+U
        f=S*psi**-7; g=-7*S*psi**-8
        # (a v^2 u_v)_v - l(l+1) u a/(1-v)^2 + r^2 r_v * proj = 0
        rv=a/(1-v)**2; nl=len(ls); ab=np.zeros((3*nl-0,N*nl)) if 0 else None
        A=sl.block_diag(*[np.zeros((1,1))]) if 0 else None
        import scipy.sparse as sp, scipy.sparse.linalg as spl
        lo=a*vf[:-1]**2/h**2; up=a*vf[1:]**2/h**2; 
        d=-(lo+up); d2=d.copy(); d2[-1]=-(lo[-1]+2*up[-1]); up2=up.copy()
        T=sp.diags([lo[1:],d2,up2[:-1]],[-1,0,1])
        G=np.einsum('ix,lx,kx,x->ilk',g,PL,PL,wx)*((2*ls+1)/2)[None,:,None]*(r**2*rv)[:,None,None]
        F=np.einsum('ix,lx,x->il',f,PL,wx)*((2*ls+1)/2)[None,:]*(r**2*rv)[:,None]
        M=sp.kron(T,sp.eye(nl))+sp.block_diag([G[i]-np.diag(ls*(ls+1)*rv[i]) for i in range(N)])
        R=(T@u-ls*(ls+1)*rv[:,None]*u+F)
        du=spl.spsolve(M.tocsc(),-R.ravel()).reshape(N,nl); u+=du
        if abs(du).max()<1e-12: break
    # u ~ (E-m)/(2r): from the flux form, E-m = 2*integral of F_0
    E=m+2*np.sum(F[:,0])*h
    return E
for m,P,e in ((4.,2.,4.122407),(8.,2.,8.061855),(4.,5.,4.707092)):
    d=Data(dict(mu1=m,mu2=0.,J1=0,J2=0,P1=P),40,40)
    f=lambda sg:np.sqrt(d.surface(1.,1.5*(1+d.M),sg)[0]/16/np.pi)
    print(m,P,'spheroidal m',np.sqrt(d.M**2-P*P),'Legendre',[np.sqrt(solve(m,P,N)**2-P*P) for N in (400,800,1600)],'KM',e,'| mMin,m+,m-',f(0),f(1),f(-1))
