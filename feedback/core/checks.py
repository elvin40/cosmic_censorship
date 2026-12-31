import numpy as np, sympy as sp
from scipy.special import jn_zeros, jv
from scipy.optimize import brentq
from scipy.integrate import quad
print("1. second-variation algebra")
H0,w=sp.symbols('H0 w',real=True)
H=H0-w                                  # first variation H + u_nu/u = H0
form=sp.expand(sp.Rational(3,4)*H**2+H*w+w**2)
m=sp.simplify(form.subs(w,sp.solve(sp.diff(form,w),w)[0]))
print("  form",form," min over w:",m); assert m==sp.Rational(2,3)*H0**2
print("2. Riccati <-> Hille")
t,D=sp.symbols('t D'); z=sp.Function('z')(t); y=sp.exp(t/2)*z
b=sp.Rational(3,2)*sp.diff(y,t)/y
res=sp.simplify((sp.diff(b,t)-b+sp.Rational(2,3)*b**2+D)-sp.Rational(3,2)*(sp.diff(z,t,2)+(sp.Rational(2,3)*D-sp.Rational(1,4))*z)/z)
print("  residual",res); assert res==0
print("3. controls for Theorem 2")
# cone dr^2/(1-m0)+r^2: -Lap+R/2 has bottom ((1-m0)/4+m0)/r^2 ; c = 2*that, alpha=4pi
print("  cones: sup c =",max(2*((1-m)/4+m) for m in np.linspace(0,1,101)),"< 11/4")
# FLRW, k=Hg flat slice: P_tot=2mu=6H^2 ; z''+((c-2)/3-1/4)z=0, c=6x^2
nu=np.sqrt(11/12); x=brentq(lambda s:jv(nu,s),3,4.5)/np.sqrt(2)
print("  FLRW: criterion fires at H r =",x," true trapping at H r = 1"); assert x>1
print("4. Theorem 1")
for u in (1,np.sqrt(2),(1+5**.5)/2,3):
    DD=1+u+u*u; p3=(u+u*u)/DD
    print("  Kasner u=%.3f: criterion R>%.3f t, direct bound of MARGIN R>%.3f t"%(u,3/(1-p3),2/(1-p3)))
    assert 3/(1-p3)>2/(1-p3)
chi=np.linspace(.01,15,2000); A=4*np.pi*np.sinh(chi)**2; V=np.pi*(np.sinh(2*chi)-2*chi)
print("  flat hyperboloid: min(A-2V) =",(A-2*V).min(),"> 0; sup 2V/A =",(2*V/A).max()); assert (A-2*V).min()>0
g=4*np.pi*chi-2*np.pi+2*np.pi*np.exp(-2*chi); i=chi<6
print("  A-2V = 4 pi chi-2 pi+2 pi e^(-2chi): max err",abs(A-2*V-g)[i].max())
# non-round test: ellipsoids in Kasner (-1,2,2)/3, t=1: criterion => theta+<0 region exists; ratio scales linearly
def ell(a,c,n=4000):   # half-axes a (x), c (y,z)
    th=(np.arange(n)+.5)*np.pi/n
    S=2*np.pi*np.sum(c*np.sin(th)*np.sqrt(a*a*np.sin(th)**2+c*c*np.cos(th)**2))*np.pi/n
    return S,4/3*np.pi*a*c*c
best=min((ell(a,1)[0]/(ell(a,1)[1]/3)*a**(1/3),a) for a in np.linspace(.3,3,271))
print("  Kasner -1/3: best axis ratio at fixed volume",best[1]," (round, as the isoperimetric inequality says)")
print("5. tube identity in Schwarzschild (interior and exterior, arbitrary tube)")
# L = lam*(d_v+f/2 d_r)*2/..: Eddington ds2=-f dv2+2dvdr ; Lb0=-d_r, L0=2d_v+f d_r, g(L0,Lb0)=-2
r0,M,al,be=sp.symbols('r M alpha beta',positive=True)
tau=sp.symbols('tau'); R=sp.Function('R')(tau); Vv=sp.Function('W')(tau)
f=1-2*M/R; Vd,Rd=sp.diff(Vv,tau),sp.diff(R,tau)
# velocity = Vd d_v+Rd d_r = (Vd/2)L0 -(Rd... ) : = aL-Lb with L=L0/mu, Lb=mu*Lb0
# d_v = (L0 + f Lb0)/2, d_r=-Lb0 -> coeff of Lb0: Vd f/2 - Rd = -mu
mu=Rd-Vd*f/2; a=Vd/2*mu
thL=2*f/R/mu
# omega: nabla_X L0 = w(X)L0 ; w(L0)=f'(r) , w(Lb0)=0 (d_r affine), so 1/2 g(nabla_V L,Lb) = -(w(V)-d ln mu)
fp=2*M/R**2
wV=Vd/2*fp*2/2*2/2
def rhs(wv):
    q=-(wv-sp.diff(mu,tau)/mu)*(1)
    return q
F=4*sp.pi*R**2*thL
for c in (sp.Rational(1,2),1,2):
    wv=Vd*fp*c
    q=-(wv-sp.diff(mu,tau)/mu)
    e=sp.simplify(sp.diff(F,tau)-(4*sp.pi*R**2*(-q*thL+a*thL**2/2)+8*sp.pi)); print("  surface-gravity factor",c,"residual",e)
