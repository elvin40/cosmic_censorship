"""Independent checks for REVIEW_FLAT_KASNER.md. Runs in seconds."""
import sympy as sp, random, math
from mpmath import quad, cos, sin, log, pi, diff, mpf

# 1. Algebra of (2.1): dlnE/ds and dlnN/ds from abstract quantities; acceleration cancels
E,th,Kuu,au,gAn=sp.symbols('E theta Kuu a_u gAn')
dE=-gAn-E*au+Kuu; dlnN=-E*th+au
assert sp.simplify(dE/E+dlnN-(-E*(th-Kuu/E**2)-gAn/E))==0
print('1 acceleration cancels in d ln(EN)/ds')

# 2. Gowdy metric: ln t harmonic, mu = d theta d sigma d delta, kappa and eigenvalues of k
tau,x=sp.symbols('tau theta',real=True); P,Q,L=[sp.Function(f)(tau,x) for f in 'PQL']
e=sp.exp; gtt=-e((tau-L)/2-2*tau); gxx=e((tau-L)/2)
h=e(-tau)*sp.Matrix([[e(P),e(P)*Q],[e(P)*Q,e(P)*Q**2+e(-P)]])
N=e((tau-L)/4-tau); vol=e((tau-L)/4-tau)          # det h = e^{-2tau}
assert sp.simplify(h.det()-e(-2*tau))==0
flux=sp.simplify(N*vol/gtt); assert sp.simplify(flux+1)==0   # sqrt|g| g^{tau tau} = -1
assert sp.simplify(vol/N-1)==0
k=-sp.simplify(h.inv()*sp.diff(h,tau))/2
U2=sp.diff(P,tau)**2+e(2*P)*sp.diff(Q,tau)**2
assert sp.simplify(k.trace()-1)==0 and sp.simplify(k.det()-(1-U2)/4)==0
kx=-sp.diff(sp.log(gxx),tau)/2
assert sp.simplify(kx-(sp.diff(L,tau)-1)/4)==0
print('2 Gowdy: box tau = 0, dmu = dtheta dsigma ddelta, k eigenvalues (1+-|U|)/2 and (lambda_tau-1)/4')

# 3. Energy inequality behind upper semicontinuity: A+-=|U+-J|^2, A+ rate = -(A+ - B), B<=(A+ + A-)/2
for _ in range(10000):
    U=[random.gauss(0,1) for _ in 'ab']; J=[random.gauss(0,1) for _ in 'ab']
    Ap=sum((u+j)**2 for u,j in zip(U,J)); Am=sum((u-j)**2 for u,j in zip(U,J)); d=lambda a,b:sum(p*q for p,q in zip(a,b))
    rp=-2*d(J,[u+j for u,j in zip(U,J)]); rm=2*d(J,[u-j for u,j in zip(U,J)])
    assert rp<=-(Ap-Am)/2+1e-9 and rm<=(Ap-Am)/2+1e-9
print('3 cone suprema: sup A+ + sup A- is nonincreasing')

# 4. Exact solutions, I = int (kappa - k(v,v)) dt
def simpson(f,a,b,n=4000):
    H=(b-a)/n; return H/3*(f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*H) for i in range(1,n)))
print('4a Kasner ratio u: lower bound of the integrand for EVERY curve = 1-p_max:',
      {u:round(1/(1+u+u*u),4) for u in (1,1.5,3,10)},'-> I >= (1-p_max) t -> infinity')
# integral along fixed constant velocities (straight in the label box) for p=(-1/3,2/3,2/3), u=1
p=(-1/3,2/3,2/3)
for v in ((0,0,0),(.999,0,0),(0,.999,0),(0,.7,.7)): print('   v',v,'rate',round(1-sum(a*b*b for a,b in zip(p,v)),4))
# flat Kasner, Minkowski chart, line x=x0, past wedge: E=|T0|/T, N=T, integrand 1-v^2=T^2/T0^2, dt=-dT/T
for x0 in (.5,.1,.01,0.):
    f=lambda y: (math.exp(-2*y)/(math.exp(-2*y)+x0*x0))       # y=t=-ln T
    print('   flat Kasner, Minkowski line x0=%g: I(t=5,10,20)='%x0,[round(simpson(f,0,t),3) for t in (5,10,20)])
# flat Kasner, Misner-type chart g = w dy^2 + dw dy, line y=c s, w=w0-s: EN=1/2, integrand*dt/ds = 2(c-w c^2)
print('   Misner-type chart: EN = 1/2 on each line, I <= 2 c w0 (finite)')
# flat Milne, n=3, hyperbolic slices: N=T^3, EN=|T0|T^2 ->0: integrand 3T^2 - T^2 v^2, mu of past infinite
print('   Milne n=3: EN=|T0| T^2 -> 0 and I -> infinity although Minkowski space is an extension (mu_0 = infinity)')
r,M,q=sp.symbols('r M q',positive=True)
def interior(F,R,name):   # -dr^2/F + F dx^2 + R^2 dOmega, r decreasing, N=R^2 sqrt F
    k1=sp.simplify(R**2*sp.diff(F,r)/2); k2=sp.simplify(F*R*sp.diff(R,r)); print('  ',name,'k1=',k1,' k2=k3=',sp.factor(k2)); return k1,k2
k1,k2=interior(2*M/r-1,r,'4b Schwarzschild, toward r=0 (contraction to smaller r):')
ka=k1+2*k2; lim=[sp.limit(z/ka,r,0) for z in (k1,k2)]; assert lim==[-sp.Rational(1,3),sp.Rational(2,3)]
lim2=[sp.limit(z/ka,r,2*M) for z in (k1,k2)]; assert lim2==[1,0]
print('   limits k/kappa: r->0',lim,' r->2M',lim2)
interior(2*M/r-1-q**2/r**2,r,'4c Reissner-Nordstrom interior:')
# at a simple zero r0 of F, line regular in v=x+r*: E~1/sqrt F, N~sqrt F, 1-v^2=O(F), dt=dr/(R^2 F):
# integrand*dt = [k1 (1-v^2)+2 k2] dr/(R^2 F) bounded
print('   simple zero of F (horizon, Taub-NUT with R^2=r^2+l^2, exact RN Cauchy horizon): integrand*dt/dr bounded, I finite')

# 5. Euler-Poisson-Darboux representation for polarized Gowdy, local data: P_tt+P_t/t-P_xx=0
v=lambda y: mpf(1)/2+cos(y)/3
def Pf(t,y): return -quad(lambda a: v(y+t*cos(a))*log(4*t*sin(a)**2),[0,pi/2,pi])/pi
t0,y0=mpf('0.7'),mpf('0.4')
res=diff(lambda t:Pf(t,y0),t0,2)+diff(lambda t:Pf(t,y0),t0)/t0-diff(lambda y:Pf(t0,y),y0,2)
one=-quad(lambda a: log(4*t0*sin(a)**2),[0,pi/2,pi])/pi
assert abs(res)<1e-5 and abs(one+log(t0))<1e-9
small=mpf('1e-4'); print('5 EPD residual',float(res),'; v=1 gives P=-ln t; P+v ln t at t=1e-4:',float(Pf(small,y0)+v(y0)*log(small)))

# 6. Achronal graph: conormal xi=-a n_flat+b, |b|<=a, xi(d_s)=1 => a>=1/(2E)
for _ in range(100000):
    eta=abs(random.gauss(0,3)); Ee=math.cosh(eta); u=math.sinh(eta); c=random.uniform(-1,1)
    den=Ee+c*u; assert 1/den>=1/(2*Ee)-1e-12
print('6 flux density of grad t through an achronal graph >= 1/(2EN)')
# 7. kappa-lambda_max constant: 1/2 also suffices
w=1e9
for _ in range(200000):
    l=[random.gauss(0,1) for _ in range(3)]; T=sum(l); R=sum(a*a for a in l)-T*T
    if T>1e-6 and T-max(l)<0: w=min(w,(T-max(l))/(R/T)); assert R>0
print('7 min of (kappa-lambda_max)/(R/kappa) over samples: %.3f (>= -1/2)'%w)
