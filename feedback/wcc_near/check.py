"""Checks for WCC_NEAR.md. Part 1 symbolic; parts 2 and 3 floating point (illustration only).
1: spherical constraint equations against the 4-dim Einstein tensor, and the mass equation.
2: construction 1.1: cut-off of data outside a ball gives an exact Schwarzschild end.
3: Lemma 3.1 for k=1: gluing of a Minkowski sphere to a slightly trapped Schwarzschild sphere."""
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
# --- 1. metric -N^2dt^2+A(t,s)^2ds^2+r(t,s)^2 dsigma^2, unit normal n=dt/N, evaluated generally
t,s,th,ph=sp.symbols('t s theta varphi'); N=sp.Function('N')(t,s);A=sp.Function('A')(t,s);r=sp.Function('r')(t,s)
x=[t,s,th,ph]; g=sp.diag(-N**2,A**2,r**2,r**2*sp.sin(th)**2); gi=g.inv()
G=[[[sum(gi[a,d]*(sp.diff(g[d,b],x[c])+sp.diff(g[d,c],x[b])-sp.diff(g[b,c],x[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
def ric(b,c): return sp.simplify(sum(sp.diff(G[a][b][c],x[a])-sp.diff(G[a][b][a],x[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(4)) for a in range(4)))
R=[ric(i,i) for i in range(4)]; R01=ric(0,1); Rs=sum(gi[i,i]*R[i] for i in range(4))
ks=sp.diff(A,t)/(N*A); kT=sp.diff(r,t)/(N*r); D=lambda f: sp.diff(f,s)/A   # K=+1/2 L_n g
rs=D(r); Gnn=R[0]/N**2+Rs/2; Gns=R01/(N*A)
print('Hamiltonian', sp.simplify(Gnn-((1-rs**2-2*r*D(rs))/r**2+2*ks*kT+kT**2)))
print('momentum   ', sp.simplify(Gns-(2*rs/r*(ks-kT)-2*D(kT))))
rr,p,k,f,E,q=sp.symbols('r p k f E q')  # p=r_s,k=k_T,f=k_s,E=pi^2+phi_s^2,q=pi*phi_s ; G_nn=E, G_ns=2q
rss=(1-p**2)/(2*rr)+rr*f*k+rr*k**2/2-rr*E/2; kp=p/rr*(f-k)-q
m=rr/2*(1-p**2+rr**2*k**2)
mp=sp.diff(m,rr)*p+sp.diff(m,p)*rss+sp.diff(m,k)*kp
print('mass       ', sp.simplify(mp-rr**2/2*(p*E-2*rr*k*q)))
# --- 2.
def cut(s,a,b):
    y=np.clip((s-a)/(b-a),0,1); return 1-y**3*(10-15*y+6*y*y)
def dcut(s,a,b):
    y=(s-a)/(b-a); return 0. if y<=0 or y>=1 else -30*y*y*(1-y)**2/(b-a)
for l in (.2,.05):
    def rhs(s,y):
        r_,p_=y; c=cut(s,1,1+l); ps=.6*c; pi_=-.4*c; kt=.15*cut(s,1,2); dk=.15*dcut(s,1,2)
        f_=kt+r_/p_*(dk+ps*pi_); return [p_,(1-p_**2)/(2*r_)+r_*f_*kt+r_*kt**2/2-r_*(ps**2+pi_**2)/2]
    r0=1.;m0=.2;p0=np.sqrt(1-2*m0/r0+(r0*.15)**2); S=solve_ivp(rhs,(1,60),[r0,p0],rtol=1e-11,atol=1e-12,max_step=.01)
    kt=.15*np.array([cut(v,1,2) for v in S.t]); M=S.y[0]/2*(1-S.y[1]**2+(S.y[0]*kt)**2)
    i=np.searchsorted(S.t,1+l); print('ell',l,'m:',m0,'->',M[-1],' drift after cut-off',np.ptp(M[i:]),' min(1-2m/r)',(1-2*M/S.y[0]).min())
# --- 3. Omega^2=1: r''=-r phi'^2 ; (r r_u)'=-1/4 ; X=phi_u: (r X)' = -r_u phi'
def b(v,a,c):  # derivative of the bump exp(-k/((v-a)(c-v)))
    if not a<v<c: return 0.
    w=(v-a)*(c-v); return np.exp(-.02/w)*.02*(a+c-2*v)/w**2
def run(th,delta,eta,full=False):
    dphi=lambda v: delta*(np.cos(th)*b(v,0,.5)+np.sin(th)*b(v,.5,1))
    back=solve_ivp(lambda v,y:[y[1],-y[0]*dphi(v)**2],(1,0),[1.,-eta],rtol=1e-11,atol=1e-13,max_step=.01,dense_output=True)
    r_=lambda v:back.sol(v)[0]; r0,rv0=back.y[:,-1]; ru0=-1/(4*rv0)
    ru=lambda v:(r0*ru0-v/4)/r_(v)
    S=solve_ivp(lambda v,y:[-ru(v)*dphi(v)],(0,1),[0.],rtol=1e-10,atol=1e-13,max_step=.005)
    return (r0,rv0,-4*(r0*ru0-.25)*(-eta),max(-4*ru(v)*back.sol(v)[1] for v in np.linspace(0,1,201))) if full else S.y[0,-1]
for eta in (0.,1e-3,1e-2):
    ang=brentq(lambda a:run(a,.3,eta),0.,np.pi); r0,rv0,om,_=run(ang,.3,eta,True)
    print('eta',eta,'angle %.6f'%ang,'phi_u(1)=%.1e'%run(ang,.3,eta),'r(0)=%.4f r_v(0)=%.4f 1-2m/r at end=%.5f'%(r0,rv0,om))
