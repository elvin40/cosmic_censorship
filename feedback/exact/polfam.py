"""Polarized family g_j (from the literature search: public repository; line element of Harada-Nakao-Nolan with kappa fixed by smoothness at u=0).
g=S^{2a}dz^2+S^{-2a}[W^2 dphi^2 - j^2 2^{2/j} S^{2a^2} du dv], S=u^j+v^j, W=v^{2j}-u^{2j}, a=-sqrt(2-1/j). 40 digits."""
import sympy as sp
from lib import *
u,v,f,z=X=sp.symbols('u v f z',real=True)
def metric(j,a):
    S=u**j+v**j; W=v**(2*j)-u**(2*j); g=sp.zeros(4,4); g[3,3]=S**(2*a); g[2,2]=S**(-2*a)*W**2
    g[0,1]=g[1,0]=-S**(2*a*a-2*a)*j**2*sp.Integer(2)**(sp.Rational(2,j))/2; return g
if __name__=='__main__':
    for j in (1,2,3,4,5):
        a=-sp.sqrt(sp.Rational(2*j-1,j)).evalf(50) if j>1 else sp.Integer(-1)
        out=[]
        for p in ((.3,1.),(0.,1.),(-.4,1.)):
            pt={u:sp.Rational(str(p[0])),v:sp.Integer(1),f:sp.Integer(0),z:sp.Integer(0)}
            g=metric(j,a); n=4
            # substitute floats early
            g0,gi,Rm=riemann_at(g,X,pt); Rc=ricci(gi,Rm); m=max(abs(sp.N(q,40)) for q in Rc); out.append((p,sp.N(m,3),sp.N(kretsch(gi,Rm),12)))
        ka=1/(j*(2-a)); print('j',j,'(point, max|Ric|, Kretschmann)',out,'  L_K:',sp.N(max(abs(q.subs({u:.3,v:1.1})) for q in lie(metric(j,a),X,[ka*u,ka*v,0,(2-2*a)/(2-a)*z])),3),flush=True)
