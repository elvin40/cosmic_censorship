"""Symplectic form on a sheared null hypersurface.
A. affine-gauge form = area-gauge form + d(corner), given linearized Raychaudhuri.
B. Wald's vacuum current on ds^2=e^{2G}(-dT^2+dY^2)+R(e^psi dx^2+e^-psi dz^2), pulled back to T-Y=const."""
import sympy as sp, itertools
# ---- A
l=sp.symbols('l'); D=sp.Function('D')(l); X=sp.Function('X')(l)
d=[sp.Function(f'd{i}')(l) for i in (1,2)]; e=[sp.Function(f'e{i}')(l) for i in (1,2)]
p=lambda f:sp.diff(f,l)
f=[sp.Function(f'f{i}')(l) for i in (1,2)]   # d_i = D' f_i, xi_i = e_i + X' f_i
d=[p(D)*q for q in f]; xi=[e[i]+p(X)*f[i] for i in (0,1)]
om=lambda i,j:(D**2*p(xi[i])+2*D*d[i]*p(X))*xi[j]-4*p(d[i])*d[j]
full=om(0,1)-om(1,0); area=D**2*(p(e[0])*e[1]-p(e[1])*e[0])
C=D**2*p(X)*(f[0]*e[1]-f[1]*e[0])-4*D*p(D)*(p(f[0])*f[1]-p(f[1])*f[0])
rD=-D*p(X)**2/4
def red(E):
    E=E.doit()
    # linearized Raychaudhuri reduces to D' f'' = -D X' e'/2
    for i in (0,1): E=E.subs(p(p(f[i])),-D*p(X)*p(e[i])/(2*p(D)))
    return sp.simplify(E.subs(p(p(p(D))),p(rD)).subs(p(p(D)),rD))
lin=[p(p(d[i]))+p(X)**2*d[i]/4+D*p(X)*p(xi[i])/2 for i in (0,1)]
print('A linearized Raychaudhuri reduces to 0:',[red(q) for q in lin])
print('A affine form - area form - d(corner) =',red(full-area-p(C)))
# ---- B
T,Y,x,z=co=sp.symbols('T Y x z')
R,ps,G=[sp.Function(n)(T,Y) for n in ('R','psi','G')]
g=sp.diag(-sp.exp(2*G),sp.exp(2*G),R*sp.exp(ps),R*sp.exp(-ps)); gi=g.inv(); N=range(4)
Ga=[[[sum(gi[a,d_]*(sp.diff(g[d_,b],co[c])+sp.diff(g[d_,c],co[b])-sp.diff(g[b,c],co[d_])) for d_ in N)/2 for c in N] for b in N] for a in N]
def h(i):
    f,c,q=[sp.Function(n+str(i))(T,Y) for n in ('phi','c','gam')]
    H=sp.diag(-2*q*sp.exp(2*G),2*q*sp.exp(2*G),R*sp.exp(ps)*f,-R*sp.exp(-ps)*f); H[2,3]=H[3,2]=R*c; return H
def cov(H): return [[[sp.diff(H[a,b],co[c])-sum(Ga[e_][c][a]*H[e_,b]+Ga[e_][c][b]*H[a,e_] for e_ in N) for b in N] for a in N] for c in N]
def wald(H1,H2,a):
    # g diagonal; w^a=P^{abcdef}(H2_bc D_d H1_ef - H1_bc D_d H2_ef)
    def half(H,DK):
        t=0; G_=lambda i:gi[i,i]
        tr=sum(G_(i)*H[i,i] for i in N)
        for b_ in N:
            for d_ in N: t+=G_(a)*G_(b_)*G_(d_)*H[b_,d_]*DK[d_][a][b_]           # g^ae g^fb g^cd
        for b_ in N:
            for c_ in N: t-=sp.Rational(1,2)*G_(a)*G_(b_)*G_(c_)*H[b_,c_]*DK[a][b_][c_]
        for c_ in N:
            for e_ in N: t-=sp.Rational(1,2)*G_(a)*G_(c_)*G_(e_)*H[a,c_]*DK[c_][e_][e_]
        for f_ in N: t-=sp.Rational(1,2)*tr*G_(a)*G_(f_)*DK[f_][a][f_]
        for e_ in N: t+=sp.Rational(1,2)*tr*G_(a)*G_(e_)*DK[a][e_][e_]
        return t
    return half(H2,cov(H1))-half(H1,cov(H2))
if __name__=='__main__':
    H1,H2=h(1),h(2); sq=sp.exp(2*G)*R
    J=sp.simplify(sq*(wald(H1,H2,0)-wald(H1,H2,1)))   # flux through T-Y=const
    Dl=lambda f:sp.diff(f,T)+sp.diff(f,Y)
    f1,f2,c1,c2=[sp.Function(n)(T,Y) for n in ('phi1','phi2','c1','c2')]
    ex=R*(f1*Dl(f2)-f2*Dl(f1)+c1*Dl(c2)-c2*Dl(c1))
    r=sp.symbols('r'); 
    for k in (sp.Rational(1,2),-sp.Rational(1,2),1,-1): 
        if sp.simplify(J-k*ex)==0: print('B: 16pi*J =',k,'* R[phi1 Dphi2 - phi2 Dphi1 + c1 Dc2 - c2 Dc1]; conformal factor drops out')
    print('B raw',J)
