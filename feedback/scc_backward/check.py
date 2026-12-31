"""Checks for SCC_BACKWARD.md. Sections: Kasner tidal integral, loss exponents, Bianchi II end state,
homothetic horizon exponent, Kerr surface gravities, linear self-similar modes."""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
def kas(u):
    d=1+u+u*u; return np.array([-u,1+u,u*(1+u)])/d
# 1. tidal integral along a generic Kasner geodesic, orthonormal frame, time x=-log t
def tidal(p,c,xend):
    # frame state: velocity from conserved momenta; transport 3 parallel vectors in ON frame e_a
    def vel(t): w=c*t**(-p); return np.r_[np.sqrt(1+w@w),w]
    D=p*(1-p)
    def riem(t):                      # R_{abcd} in ON frame, only R_{0i0i}, R_{ijij}
        R=np.zeros((4,)*4)
        def put(a,b,v):
            R[a,b,a,b]+=v;R[b,a,b,a]+=v;R[a,b,b,a]-=v;R[b,a,a,b]-=v
        for i in range(3): put(0,i+1,D[i]/t**2)
        for i in range(3):
            for j in range(i): put(i+1,j+1,p[i]*p[j]/t**2)
        return R
    eta=np.diag([-1.,1,1,1])
    v0=vel(1.); 
    # initial ON triad orthogonal to v0
    E=[]
    for i in range(3):
        e=np.eye(4)[i+1]; e=e+(e@eta@v0)*v0
        for f in E: e=e-(e@eta@f)*f
        E.append(e/np.sqrt(e@eta@e))
    def rhs(x,y):                     # d/dx with t=e^{-x}, moving to t->0; ds=dt/v^0
        t=np.exp(-x); v=vel(t); E=y[:12].reshape(3,4); P=y[12:21].reshape(3,3)
        ds=t/v[0]
        # nabla_v e: connection of diag frame: D_{e_i}e_0=p_i/t e_i, D_{e_i}e_i=p_i/t e_0
        dE=np.zeros_like(E); k=p/t
        dE[:,0]=-(E[:,1:]*(k*v[1:])).sum(1); dE[:,1:]=-E[:,[0]]*(k*v[1:])
        # motion toward t->0 is past-directed: use velocity (-v0,-w)->sign: reverse parameter
        R=riem(t); M=np.einsum('abcd,ia,b,jc,d->ij',R,E,v,E,v)
        return np.r_[(-dE*ds).ravel(),(M*ds).ravel(),(P**2).sum()*ds]
    s=solve_ivp(rhs,[0,xend],np.r_[np.ravel(E),np.zeros(9),0.],rtol=1e-9,atol=1e-12,method='DOP853',dense_output=True)
    I=lambda x:s.sol(x)[-1]
    E=s.y[:12,-1].reshape(3,4); err=abs(E@eta@E.T-np.eye(3)).max()/ (abs(E).max()**2)
    return (np.log(I(xend))-np.log(I(xend-2)))/2, err
print("1. Kasner: growth exponent of I(t) ~ t^-q, predicted q=1+p_max")
for u in (1.,1.5,2.,3.,6.):
    p=kas(u); q,e=tidal(p,np.array([.7,.5,.9]),9.); print(f"  u={u}: q={q:.3f} predicted {1+p.max():.3f} frame err {e:.1e}")
# 2. worst-case versus directional condition
U=np.linspace(1,300,200001); P=np.stack([-U,1+U,U*(1+U)])/(1+U+U*U)
print("2. min over triples of p3-2p1 (worst-case method needs <1):",(P.max(0)-2*P.min(0)).min()," max of -1-p1 (quadratic-remainder form needs <0):",(-1-P.min(0)).max())
# 3. Bianchi II end state for D!=C
for d in (0.,.02,.1):
    C,Dd=1.,1+d; r=np.sqrt(C*Dd); e=np.array([C-r,Dd-r,r]); e/=e.sum(); print("3. delta",d,"end exponents",e.round(5),"sum sq",(e@e).round(6))
    n=.4; g0=-np.sqrt(C*Dd-n*n/4)
    f=solve_ivp(lambda x,y:[-y[1],.5*n*n*np.exp(4*y[0])],[0,60],[0,g0],rtol=1e-10,atol=1e-13); assert abs(f.y[1,-1]-r)<1e-6 # c'=-> +sqrt(CD)
# 4. Kerr
a=np.array([.1,.5,.9,.99]); rp=1+np.sqrt(1-a*a); rm=2-rp; print("4. Kerr kappa_-/kappa_+ for a/M",a,((rp**2+a*a)/(rm**2+a*a)).round(2))
# 5. self-similar linear waves smooth at both cones
x=sp.symbols('x')
for l in range(1,6):
    F=(1-x**2)*sp.diff(sp.legendre(l,x),x); assert sp.simplify((1-x**2)*sp.diff(F,x,2)+l*(l+1)*F)==0
print("5. (1-x^2)P_l' solves the degree-0 wave equation, l=1..5: ok")
