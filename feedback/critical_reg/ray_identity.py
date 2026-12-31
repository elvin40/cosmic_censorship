# 1/2 int_0^t d_t h_nn(s, x0+n s) ds = 1/2 [Phi_n h]_0^t, Phi_n = Fourier multiplier acting by h_nn/(1 -+ n.xi/|xi|); |symbol| <= 2|a|
import numpy as np
rng=np.random.default_rng(0); worst=0; ratio=0
for _ in range(2000):
    n=rng.normal(size=3); n/=np.linalg.norm(n); xi=rng.normal(size=3)*10**rng.uniform(-1,2); K=np.linalg.norm(xi); e=xi/K
    A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); A=A+A.T; P=np.eye(3)-np.outer(e,e); A=P@A@P; A-=P*np.trace(A)/2
    sg=rng.choice([-1,1]); c=n@e; ann=n@A@n; m=ann/(1+sg*c); ph=K*(c+sg); t=rng.uniform(0,3)
    s=(np.polynomial.legendre.leggauss(60)[0]+1)/2; w=np.polynomial.legendre.leggauss(60)[1]/2
    cells=int(abs(ph*t)/20)+1; num=sum(np.sum(w*1j*sg*K*ann*np.exp(1j*ph*(j+s)*t/cells))*t/cells for j in range(cells))
    ex=sg*1.0*m*(np.exp(1j*ph*t)-1)*sg
    worst=max(worst,abs(num-ex)/np.linalg.norm(A)); ratio=max(ratio,abs(m)/np.linalg.norm(A))
print("max error",worst,"max |symbol|/|a|",ratio)
assert worst<1e-9 and ratio<=2**.5+1e-9
