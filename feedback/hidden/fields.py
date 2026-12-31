"""Exact checks for g_j and g_eps: Ricci=0 at a rational point (g_eps, g_1), L_K g=2g weights, K=d_z-twist, first integral |E_p|=|E_q| for g_eps with p=u,q=v."""
import sys; sys.path.insert(0,'../exact')
import sympy as sp
from lib import riemann_at,ricci
h,r,z,f,e=sp.symbols('eta rho z phi epsilon',positive=True)
G=h**4+e**2*r**4;H=h**2+e**2*r**2;A=e*r**2*h**2*(r**2-h**2)/H
g=sp.Matrix([[-G,0,0,0],[0,G,0,0],[0,0,H/G,H/G*A],[0,0,H/G*A,sp.cancel(H/G*A**2+r**2*h**2*G/H)]])
for ev in (0,sp.Rational(1,3),2):
    _,gi,Rm=riemann_at(g.subs(e,ev),[h,r,z,f],{h:sp.Rational(3,2),r:sp.Rational(2,5)}); print('eps',ev,'Ricci',ricci(gi,Rm).applyfunc(sp.simplify)==sp.zeros(4,4))
# twist potential: om_eta = -(lam^2/W) A_rho, om_rho=-(lam^2/W)A_eta (sign convention of either orientation)
lam=H/G; W=r*h
oh=sp.factor(lam**2/W*sp.diff(A,r)); orr=sp.factor(lam**2/W*sp.diff(A,h)); print('closed:',sp.simplify(sp.diff(oh,r)-sp.diff(orr,h))==0)
# om homogeneous of degree -2: om=-(eta om_eta+rho om_rho)/2
om=sp.factor(-(h*oh+r*orr)/2); print('omega=',om,' axis omega/lam=',sp.limit(om/lam,r,0),' at u=0:',sp.simplify(om.subs(r,h)))
En=lambda a:(sp.diff(lam,h)+a*sp.diff(lam,r))**2+(sp.diff(om,h)+a*sp.diff(om,r))**2
print('|E_p|=|E_q|:',sp.simplify(En(1)-En(-1))==0)
S=(H*0+1/(h**2+sp.I*e*r**2)); print('Ernst guess 1/E:',sp.simplify(1/(lam+sp.I*om)),sp.simplify(1/(lam-sp.I*om)))
