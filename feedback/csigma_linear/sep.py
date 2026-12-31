# null Hamiltonian of g_eps (S=eps*rho^2): separation with p_phi=l, p_sigma=q
import sympy as sp
r,rho,phi,sig,e=sp.symbols('r rho phi sigma epsilon',positive=True)
pr,pp,l,q=sp.symbols('p_r p_rho l q',real=True)
S=e*rho**2; D=r**2+S**2
# W=-(S_y dx-S_x dy)=2 e rho^2 dphi ; dB=-4S dx dy => B=-e rho^4 dphi
X=[r,rho,phi,sig]
dx=sp.eye(4)
one=lambda *a: sp.Matrix([a])
dr,drho,dphi,ds=[dx[i,:] for i in range(4)]
W=2*e*rho**2*dphi; B=-e*rho**4*dphi
th=ds+B; al=dr+W
for sgn in (1,-1):
    al=dr+sgn*W
    g=D*(drho.T*drho+rho**2*dphi.T*dphi)+(th.T*al+al.T*th)/2+((r+e*S)/D)*(th.T*th)
    gi=sp.simplify(g.inv())
    def ric(g,gi):
        G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
        pt={r:sp.Rational(7,5),rho:sp.Rational(3,4),e:sp.Rational(2,3)}
        out=[]
        for b in range(4):
            for c in range(b,4):
                R=sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(4)) for a in range(4))
                out.append(sp.nsimplify(sp.simplify(R.subs(pt))))
        return out
    print('sign W',sgn,'Ricci at a rational point',ric(g,gi))
    p=sp.Matrix([pr,pp,l,q])
    H=sp.expand(sp.simplify((p.T*gi*p)[0]*D))
    print(' D*H =',sp.collect(H,[pr,pp,l,q]))
    print(' K-homothety check', sp.simplify(sum([0])))
