"""Checks for R1.md: linearization at the state a=1, theta=1, zeta=-1; solenoid periodic orbits; table N against kappa."""
import sympy as sp, numpy as np
# 1. dispersion: dth/dt=W(a th+z), a_s=(1+a)(th^2-a), z_s=-a z-th; perturbation e^{G t+al s}
a,th,z,al,G,e,A,Z,T=sp.symbols('a th z al G e A Z T')
at={a:1+e*A,th:1+e*T,z:-1+e*Z}
lin=lambda x: sp.diff(x.subs(at),e).subs(e,0)
f1,f2,f3=a*th+z,(1+a)*(th**2-a),-a*z-th
assert all(f.subs({a:1,th:1,z:-1})==0 for f in(f1,f2,f3))   # exact state; aθ+ζ=0 and θ_s=0, so δW drops out
s=sp.solve([al*A-lin(f2),al*Z-lin(f3)],[A,Z],dict=True)[0]
g=sp.simplify(lin(f1).subs(s)/T); print('rate G(alpha) =',sp.factor(g)); assert sp.simplify(g-1-3/(al+1))==0
print('static perturbations (G=-alpha):',sp.solve(g+al,al))
# 2. time stepping of the linear system against e^t exp(3tJ), J f = e^{-s} int_{-inf}^s e^{s'}f
def run(n,L=12.,t1=1.5):
    s=np.linspace(-L,0,n);h=s[1]-s[0]
    f0=np.exp(-(s+4)**2)*(1+.5*np.sin(3*s))
    def cum(lam,src):  # y'=-lam y+src, trapezoid (implicit), y(-L)=0
        y=np.zeros(n)
        for i in range(1,n): y[i]=((1-lam*h/2)*y[i-1]+h/2*(src[i]+src[i-1]))/(1+lam*h/2)
        return y
    def rhs(f): da=cum(2,4*f); return f+da+cum(1,da-f)
    J=lambda f:cum(1,f)
    m=150;dt=t1/m;f=f0.copy()
    for _ in range(m):
        k1=rhs(f);k2=rhs(f+dt/2*k1);k3=rhs(f+dt/2*k2);k4=rhs(f+dt*k3);f=f+dt/6*(k1+2*k2+2*k3+k4)
    g=f0.copy();term=f0.copy()
    for j in range(1,40): term=3*t1/j*J(term);g=g+term
    g*=np.exp(t1)
    return abs(f-g).max()/abs(g).max(),(f/np.maximum(f0*np.exp(t1),1e-300))[f0>1e-8].min()
for n in(401,801): d,q=run(n);print(f'n={n}: max difference {d:.2e}; min of evolved/(e^t initial) {q:.4f}'); assert q>1
# 3. solenoid: periodic points, one unstable multiplier 2^n, dense in the attractor
rng=np.random.default_rng(0)
def per(n,k):   # period-n point x=k/(2^n-1), y from the contraction, exact rational angles
    N=2**n-1;y=np.zeros(2);j=k
    for _ in range(n*12): y=y/4+np.array([np.cos(2*np.pi*j/N),np.sin(2*np.pi*j/N)])/2;j=(2*j)%N
    return k/N,y
def att(bits):  # attractor point with prescribed past and future angle
    j=0
    y=np.zeros(2)
    xs=[]
    for i in range(len(bits)//2): xs.append(sum(b/2**(m+1) for m,b in enumerate(bits[i:i+50])))
    for x in xs[:-1]: y=y/4+np.array([np.cos(2*np.pi*x),np.sin(2*np.pi*x)])/2
    return xs[-1],y
bits=rng.integers(0,2,200);X,Y=att(bits);i=99
for w in(4,8,12):  # periodic word centred at the point
    word=list(bits[i-w:i+w]);n=2*w;k=int(''.join(map(str,word[w:]+word[:w])),2);px,py=per(n,k)
    print(f'solenoid: period {n}, multiplier 2^{n}, distance to a random attractor point {abs(px-X)+np.linalg.norm(py-Y):.1e}')
# 4. N is not a function of the mean blueshift (values from INDEX_FORMULA, STABLE_NAKED, NAKED_MODE)
tab=[(.3333,0,'K0'),(.386,1,'(1,1)'),(.550,2,'(2,1)'),(.5761,1,'K1'),(.661,3,'(2,2)'),(.682,3,'(3,1)'),(.6969,2,'K2'),(.730,4,'(3,2)'),(.758,4,'(4,1)'),(.768,5,'(3,3)'),(.805,5,'(5,1)'),(.8245,7,'(4,4)'),(.838,6,'(6,1)')]
print('N along increasing mean rate:',[n for _,n,_ in sorted(tab)])
