"""Small checks for UNCERTAINTY.md. Run: ../.venv/bin/python checks.py > checks.log"""
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
rng=np.random.default_rng(1)

# 1. Focusing dichotomy: D''=-V D, D(0)=0, D'(0)=1 on [0,1]; B=sup_x x*int_x^1 V
#    claim: B<=1/4 -> D'(1)>0 ;  B>=1 -> D' vanishes somewhere in (0,1]
def shoot(V,x):                      # piecewise constant V on cells: exact propagator
    y,p=0.,1.; pmin=1.
    for v,h in zip(V,np.diff(x)):
        w=np.sqrt(v)
        if w*h>1e-9: y,p=y*np.cos(w*h)+p*np.sin(w*h)/w,-y*w*np.sin(w*h)+p*np.cos(w*h)
        else: y,p=y+p*h,p-v*h*y
        pmin=min(pmin,p)
        if y<=0: return -1.
    return pmin
def B(V,x):
    tail=np.cumsum((V*np.diff(x))[::-1])[::-1]   # int_{x_i}^1; sup inside a cell is of x*(c-v x): check vertex too
    b=0
    for i,v in enumerate(V):
        T=tail[i]+v*x[i]; c=np.clip(T/(2*v) if v>0 else x[i+1],x[i],x[i+1])
        b=max(b,x[i]*tail[i],c*(T-v*c),x[i+1]*(T-v*x[i+1]))
    return b
x=np.concatenate([[0],np.geomspace(1e-9,1,1500)])
lo=[];hi=[];crit=[]
for k in range(300):
    kind=k%3; t=np.log(x[1:])
    if kind==0: V=np.exp(rng.normal()*np.sin(rng.uniform(.1,3)*t+rng.uniform(0,6)))/x[1:]**2
    elif kind==1: V=np.zeros(1500); j=rng.integers(300,1500,rng.integers(1,6)); V[j]=rng.uniform(0,1,len(j))/np.diff(x)[j]/x[1:][j]
    else: V=x[1:]**rng.uniform(-1.9,8)
    V=V/B(V,x)
    a,b=0.,1.5                         # critical coupling: smallest B at which D' reaches 0
    for _ in range(30):
        m=.5*(a+b); a,b=(m,b) if shoot(m*V,x)>0 else (a,m)
    crit.append(b)
print("1. critical B over 1500 profiles: min %.4f max %.4f (claimed in [1/4,1])"%(min(crit),max(crit)))
assert min(crit)>.25 and max(crit)<=1.0005
V=1/x[1:]**2; V/=B(V,x)
print("   V=c/x^2 on [1e-L,1]:",end=" ")
for L in (2,4,8,16,32):
    # exact: s=log x, D=x^{1/2}f, f''=(1/4-c)f ; c=1/4+w^2, start at x0 flat. D'=0 : tan formula
    from scipy.optimize import brentq
    T=L*np.log(10)
    f=lambda w:(1*np.cos(w*T)+ (.5)*np.sin(w*T)/w)*.5+(-w*np.sin(w*T)+.5*np.cos(w*T))
    ws=np.linspace(1e-6,3/T*1.2,4000); vals=f(ws); i=np.where(vals[:-1]*vals[1:]<0)[0][0]
    w=brentq(f,ws[i],ws[i+1]); c=.25+w*w; print("L=%d: c=%.4f"%(L,c),end="; ")
print()

# 2. trapped section on a Minkowski incoming cone with cap flux: 1+Lap(psi) < (m/2) e^psi, R=e^-psi
#    axisymmetric cap: Lap psi = g-1, g=2/(1-cos th) in cap; report sup of min R (units of m)
print("2. cap angle, minR/m, minR/(m th^4)")
for th in (1.5,.8,.4,.2,.1,.05):
    mu0=np.cos(th); g0=2/(1-mu0)
    # (1-mu^2)psi_mu = F(mu)= -int_mu^1 (g-1) dmu'
    def dpsi(mu): 
        F=-(g0-1)*(1-mu) if mu>mu0 else -((g0-1)*(1-mu0)-(mu0-mu))
        return F/(1-mu*mu)
    top=quad(dpsi,mu0,1-1e-12)[0]                  # psi(1)-psi(edge)  (<0)
    psicap=min(0,top); far=-quad(dpsi,-1+1e-12,mu0)[0]  # psi(-1)-psi(edge)
    # condition at all cap points: g0<(m/2)e^{psi}: worst at min psi in cap (pole): e^{psi_pole}=2 g0/m
    psi_max=np.log(2*g0)-top+far; Rmin=np.exp(-psi_max); print("   %.2f  %.3e  %.4f"%(th,Rmin,Rmin/th**4))

# 3. TT Hardy constant on R^3, j sector by j sector. Orbital decomposition of symmetric trace-free
#    tensors: L=j-2..j+2; div couples L->L'=L+-1 with Racah coefficients.
from sympy.physics.wigner import wigner_6j
from sympy import S
def tt(j,parity,lam):
    Ls=[L for L in ((j-2,j,j+2) if parity=='e' else (j-1,j+1)) if L>=0 and abs(L-2)<=j<=L+2]
    Lp=[l for l in ((j-1,j+1) if parity=='e' else (j,)) if l>=0 and abs(l-1)<=j<=l+1]
    a=-.5+1j*lam; M=np.zeros((len(Lp),len(Ls)),complex)
    for r,l in enumerate(Lp):
        for c,L in enumerate(Ls):
            if abs(l-L)!=1: continue
            rad=(a+L+1)*(-np.sqrt(L)) if l==L-1 else (a-L)*np.sqrt(L+1)   # reduced gradient <l||grad||L>
            M[r,c]=rad*float(wigner_6j(l,L,1,2,1,j))*np.sqrt(5)
    return Ls,M
def hardy(j,parity,lam):
    Ls,M=tt(j,parity,lam); D=np.diag([lam**2+.25+L*(L+1) for L in Ls])
    u,s,vh=np.linalg.svd(M); k=vh[len([t for t in s if t>1e-10]):].conj().T
    return eigh(k.conj().T@D@k,eigvals_only=True)[0] if k.shape[1] else np.inf
# control of the coefficients: constant tensors (j=2,L=0,a=0) are div free; plane-wave-like test below
def control():
    # j=2 even: hessian of harmonic polynomial of degree 4 -> L=2,j=4... use polynomial TT tensors:
    # Hess(P_l), P_l harmonic degree l: trace free, div free, pure L=l-2, j=l, homogeneity l-2
    out=[]
    for l in (3,4,5):
        L=l-2;j=l;a=L
        for lp in (L-1,L+1):
            if lp<0 or not abs(lp-1)<=j<=lp+1: continue
            rad=(a+L+1)*(-np.sqrt(L)) if lp==L-1 else (a-L)*np.sqrt(L+1)
            out.append(abs(rad*float(wigner_6j(lp,L,1,2,1,j))))
    return max(out)
print("3. control (Hessians of harmonic polynomials, must be 0): %.1e"%control())
lams=np.linspace(0,6,601)
for par in 'eo':
    print("   parity",par,[(j,round(min(hardy(j,par,l) for l in lams),4),round(lams[int(np.argmin([hardy(j,par,l) for l in lams]))],2)) for j in (2,3,4,5)])

# 4. log-scale sums: phases xi_j=+-1; J scales; sup over 2^J tree paths (branching walk) grows like cJ, one path like sqrt J
print("4. J, max over 2^J tree leaves /J, std of one path /sqrt J")
for J in (8,12,16,20):
    r=[]
    for _ in range(20):
        s=np.zeros(1)
        for _ in range(J): s=np.repeat(s,2)+rng.standard_normal(2*len(s))
        r.append(s.max()/J)
    print("   %d %.3f %.3f"%(J,np.mean(r),s.std()/np.sqrt(J)))
print("   limit sqrt(2 log 2)=%.3f"%np.sqrt(2*np.log(2)))

# 5. independent check of the TT Hardy constant (j=2, even): explicit Cartesian fields, exact algebra
import sympy as sp
X=sp.symbols('x y z',real=True); r2=sum(t*t for t in X); r=sp.sqrt(r2)
e=sp.diag(1,1,-2); I3=sp.eye(3); xv=sp.Matrix(X)
ex=e*xv; q=(xv.T*ex)[0]
T0=e
T2=(xv*ex.T+ex*xv.T-sp.Rational(2,3)*I3*q)/r2-sp.Rational(2,3)*e
P4=q*xv*xv.T-(r2/7)*(q*I3+2*(xv*ex.T+ex*xv.T))+(r2**2/35)*2*e    # trace-free part of x x x x contracted with e
P4=P4/r2**2
a=sp.Rational(-1,2)
def div(T): return [sum(sp.diff(T[i,j],X[i]) for i in range(3)) for j in range(3)]
def sph(f):                                     # exact-enough sphere mean by Gauss x trapezoid
    g=sp.lambdify(X,f,'numpy'); m,w=np.polynomial.legendre.leggauss(12); ph=np.arange(16)*2*np.pi/16
    M,P=np.meshgrid(m,ph,indexing='ij'); S_=np.sqrt(1-M**2); v=g(S_*np.cos(P),S_*np.sin(P),M)*np.ones_like(M)
    return float((w[:,None]*v).sum()/2/16)
Ts=[T0,T2,P4]
G=np.array([[sph(sum(A[i,j]*C[i,j] for i in range(3) for j in range(3))) for C in Ts] for A in Ts])
print("5. Gram matrix off-diagonal (must be 0): %.1e"%abs(G-np.diag(np.diag(G))).max(), " trace P4:",sp.simplify(P4.trace()))
Ds=[div(r**a*T) for T in Ts]
DG=np.array([[sph(sum(A[i]*C[i] for i in range(3))) for C in Ds] for A in Ds])
w_,V_=np.linalg.eigh(DG/np.sqrt(np.outer(np.diag(G),np.diag(G)))); c=V_[:,0]
print("   divergence eigenvalues",w_," constant = %.6f"%(.25+(c**2*np.array([0,6,20])).sum()/(c**2).sum()))
print("   racah value %.6f"%hardy(2,'e',0.))
