# Checks for DIRECTION.md. Run: ../.venv/bin/python check.py
import numpy as np, sympy as sp
rng=np.random.default_rng(1)
# 1. homothetic vacuum cone at a fixed generator: gamma=e^{2s}g0, L=K-Y, chi=g0-sym dY, vacuum Raychaudhuri => A=D+d^2/D
yb,d,A,n=sp.symbols('yb d A n',real=True); D=1-yb
q=(d/A)**2; m=D/A                       # m=-P log(area)^{1/2}, q=|sigma_P|^2/2
sol=sp.solve(sp.numer(sp.together(m**2-m+q)),A); print('A =',sol, ' D+d^2/D =',sp.factor(D+d**2/D))
assert sp.simplify(sol[0]-(D+d**2/D))==0
# 2. Theorem 2: no rotation => 2-A-y2 = 1+d(1-y1)/(1-yb), y1,2=yb+-d
assert sp.simplify(2-sol[0]-(yb-d)-1-d*(1-yb-d)/(1-yb))==0
def W(yb,d,om):
    A=(1-yb)+d*d/(1-yb); r=np.sqrt(max(d*d-om*om,0)); y=np.array([yb+r,yb-r])
    return A,y,max(np.maximum(y,0)+np.maximum(2-A-y,0))
S=[W(1-10**rng.uniform(-1,1),10**rng.uniform(-2,1),0) for _ in range(200000)]
print('no rotation: min W over 2e5 samples',min(w for _,_,w in S)); assert min(w for _,_,w in S)>=1-1e-12
S=[W(rng.uniform(-3,.9),10**rng.uniform(-2,.7),10**rng.uniform(-2,1)) for _ in range(200000)]
neg=[(a,y) for a,y,w in S if w<=0]; print('with rotation: samples with W<=0:',len(neg))
assert all(max(2-a,*y,*(2-a-y))<=0 for a,y in neg)   # W<=0 <=> all five exponents <=0
# 3. Kasner, all triples, axis 3: exact A=1+p3, y_j=p_j-p3; offsets decay with 1-p_j
for u in np.linspace(1,30,60):
    p=np.array([-u,1+u,u*(1+u)])/(1+u+u*u); a=1+p[2]; y=p[:2]-p[2]
    D_=1-y.mean(); dd=(y[1]-y[0])/2; assert abs(D_+dd**2/D_-a)<1e-12
    assert np.allclose(2-a-y,1-p[:2]); w=max(np.maximum(y,0)+np.maximum(2-a-y,0)); assert abs(w-(1-p[0]))<1e-12
print('Kasner axis 3: A=1+p3<2, W=1-p1 in',(1,4/3))
# numerical test of the exponents: perturbed null geodesics x_i=a_i+int c_i s^{-2p_i}/w, Kasner(-1,2,2)/3, near axis 3
from scipy.integrate import quad
p=np.array([-1,2,2])/3
def pos(c,a,t):
    w=lambda s:np.sqrt((c**2*s**(-2*p)).sum()); return np.array([a[i]+quad(lambda v:3*v*v*c[i]*v**(-6*p[i])/w(v**3),0,t**(1/3),epsabs=1e-13,epsrel=1e-12)[0] for i in range(3)])
def resc(c,a,t): x=pos(c,a,t)/t**(1-p); return x
e=1e-5;c0=np.array([0,0,1.]);z=np.zeros(3)
for name,dc,da,i,ex in (('y (generator label)',[e,0,0],z,0,p[0]-p[2]),('p (offset in x1)',z,[e,0,0],0,1-p[0]),('w (offset in x3)',z,[0,0,e],2,1-p[2])):
    f=[abs(resc(c0+dc,z+da,t)[i]-resc(c0,z,t)[i]) for t in (1e-2,1e-3)]; g=np.log(f[1]/f[0])/np.log(10)
    print(f'  exponent {name}: {g:.5f}  predicted {ex:.5f}'); assert abs(g-ex)<1e-3
# 4. constant: caustic before the tip iff (1/2)|sigma_P|^2>1/4: D''=-q D/lam^2, in tau: D_tt + D_t + qD=0
for q in (.09,.24,.26,.5):
    r=np.roots([1,1,q]); t0=np.pi/abs(r[0].imag) if abs(r[0].imag)>0 else np.inf
    print('q',q,'roots',np.round(r,4),'zero of D within tau <=',round(t0,3)); assert (t0<np.inf)==(q>.25)
# 5. constant rate at all fixed generators is possible: gradient-type field with 2 sinks, 2 sources, 2 saddles, equal d/D=c
c=.3
for typ,(y1) in (('sink',-1.),('source',.3),('saddle',.2)):
    # solve (y1-y2)/2 = c(1-(y1+y2)/2) or with opposite sign for y2
    y2s=[(y1*(1+c)-2*c)/(1-c),(y1*(1-c)+2*c)/(1+c)]
    ok=[y for y in y2s if y<1 and ((typ=='sink' and y<0) or (typ=='source' and y>0) or (typ=='saddle' and y*y1<0))]
    Dv=1-(y1+ok[0])/2; dv=abs(y1-ok[0])/2; print(typ,'y=',(y1,round(ok[0],4)),'n=',dv**2/(Dv**2+dv**2)); assert abs(dv/Dv-c)<1e-12
# 6. memory: C=|u|^P F(z), z=-log|u|; mass aspect m=|u|^{2P-1}(quadratic)+|u|^P(linear): periodic solution unique, no solvability condition
P,k,N=1.0,2*np.pi/3.4,64
z=np.arange(N)*2*np.pi/k/N; ik=1j*k*np.fft.fftfreq(N,1/N)
F=np.cos(k*z)+.3*np.sin(3*k*z)+.2; dz=lambda f:np.fft.ifft(ik*np.fft.fft(f)).real
news=P*F-dz(F)                        # -dC/du with |u|=-u, times |u|^{1-P}
src=-news**2/8                        # Delta m: d/du(|u| M)= -M+M_z = src
M=np.fft.ifft(np.fft.fft(src)/(-1+ik)).real
print('mass aspect residual',abs(-M+dz(M)-src).max(),'min |1-ik|',abs(-1+ik).min(),' news jump amplitude at u*:',np.ptp(news))
assert abs(-M+dz(M)-src).max()<1e-12
echo=[np.exp(-j*3.4) for j in range(40)]; print('sum of memory over echoes, ratio to first:',sum(echo),'=1/(1-e^-3.4)=',1/(1-np.exp(-3.4)))
print('all checks passed')
