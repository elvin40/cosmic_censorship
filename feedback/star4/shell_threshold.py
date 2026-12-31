"""Leading-order short-pulse threshold (STAR4.md 3.3). R0 solves R - Lap R + |grad R|^2/R = M/2 on S^2, i.e. phi=-log R: Lap phi + 1 = (M/2) e^phi.
Axisymmetric Legendre-Gauss collocation + Newton. Checks: constant M; homogeneity R0[s^2 M]=s^2 R0[M]; mean(M/R0)=2; min R0 <= mean M/2;
strict subsolution / supersolution perturbation of 3.4; concavity of min R0 in M; cap value of SHARP.md 8.3 (n=2: 1.36749)."""
import numpy as np
from numpy.polynomial import legendre as L
def setup(N):
    x,w=L.leggauss(N);V=L.legvander(x,N-1);l=np.arange(N);inv=(V*w[:,None]).T*((2*l+1)/2)[:,None]
    return x,w/2,V@np.diag(-l*(l+1.))@inv
def R0(M,D):
    p=np.full(len(M),-np.log(M.mean()/2))
    F=lambda p:D@p+1-M/2*np.exp(p)
    for _ in range(200):
        f=F(p);dp=np.linalg.solve(D-np.diag(M/2*np.exp(p)),-f);t=1.
        while t>1e-6 and np.linalg.norm(F(p+t*dp))>(1-t/4)*np.linalg.norm(f): t/=2
        p=p+t*dp
        if np.abs(dp).max()<1e-11: break
    assert np.abs(F(p)).max()<1e-6,np.abs(F(p)).max()
    return np.exp(-p)
if __name__=="__main__":
    x,w,D=setup(120);rng=np.random.default_rng(1)
    assert np.allclose(R0(np.full(120,3.),D),1.5)
    prof=lambda:(np.polynomial.legendre.legval(x,rng.normal(size=7)/np.arange(1,8)))**2
    worst=9
    for k in range(200):
        M=prof();N=prof();R=R0(M,D);assert np.allclose(R0(2.3*M,D),2.3*R,rtol=1e-7)
        assert abs((w*M/R).sum()-2)<1e-7 and R.min()<=(w*M).sum()/2+1e-9
        worst=min(worst,R0((M+N)/2,D).min()/((R.min()+R0(N,D).min())/2))
    print('200 random profiles: identities hold; smallest min R0(mean)/mean of min R0 = %.4f (concave if >=1)'%worst)
    # perturbation: Lap psi = 1 - chi, chi>=0 supported where M>0
    M=np.where(x>0,(x**2)**3,0.)*4;R=R0(M,D);chi=np.where(x>.5,(x-.5).clip(0)**4,0);chi/=(w*chi).sum()
    psi=np.linalg.lstsq(D,1-chi,rcond=None)[0];psi-=psi.min();P=lambda R:R*(1-D@np.log(R))
    for e in(1e-3,1e-2):
        sub=(P(R*np.exp(e*psi))-(1+30*e)*M/2)/e;sup=(P(R*np.exp(-e*psi))-(1-30*e)*M/2)/e
        print('eps',e,'strict sub (max, must be <0) %.3f'%sub.max(),' strict super (min, must be >0) %.3f'%sup.min())
        assert sub.max()<0<sup.min()
    for N in(100,200,400):  # discontinuous cap, slow convergence
        x,w,D=setup(N);r=R0(np.where(x>0,1.,0.),D);print('hemisphere N',N,'A_c^2/8 = %.4f (SHARP 1.3675)'%(1/r.min()/8))
