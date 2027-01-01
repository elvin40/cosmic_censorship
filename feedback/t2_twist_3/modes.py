"""Linearized vacuum perturbations of the twisted plane wave (4.1) of T2_TWIST_2.md, invariant under both Killing fields.
Part 1: scalar spectrum. Part 2: the explicit growing gravitational mode, checked by the linearized Ricci tensor."""
import sympy as sp
x,y,z,T=X4=sp.symbols('x y z T',real=True); q=sp.symbols('q',positive=True); c=sp.Integer(1)
# 16 om^2/c^2 = (1-q^2)/2
om=sp.sqrt((1-q**2)/32); rho=sp.symbols('rho',positive=True); sig=sp.symbols('sigma')
B2=-(1-q)**2/16; s2=rho+B2*y**2
def op(f,sg=0):  # wave operator on e^{i sg z} f(y,rho)
    return sp.diff(f,y,2)-8*om**2*y*sp.diff(f,y,rho)+(16*om**4*y**2-rho)*sp.diff(f,rho,2)-(1+4*om**2-2*sp.I*sg)*sp.diff(f,rho)
print('Part 1. modes s2^(chi)*(y^m+a s2 y^(m-2)+...), chi=-(1-q)(1+2m)/4+2 i sigma, degree d=m+2chi=q m-(1-q)/2+4 i sigma')
S=sp.symbols('S',positive=True)
for m in range(6):
    chi=-(1-q)*(1+2*m)/4+2*sp.I*sig; a=sp.symbols('a1:4'); n=m//2
    f=s2**chi*(y**m+sum(a[j-1]*s2**j*y**(m-2*j) for j in range(1,n+1)))
    r=sp.expand(sp.simplify(sp.expand(sp.simplify(op(f,sig)*s2**(2-chi))).subs(rho,S-B2*y**2)))
    eqs=sp.Poly(r,y,S).coeffs() if r!=0 else []
    eqs=[sp.simplify(e) for e in eqs]; eqs=[e for e in eqs if e!=0]
    sol=sp.solve(eqs,a[:n],dict=True) if n else ([{}] if not eqs else [])
    print(' m',m,'solved:',bool(sol), sol[0] if sol and n<2 else '')
# Part 2
def num_check(sgn,OV):
    O=sp.symbols('omega',positive=True); g=sp.Matrix([[1,0,O*y,0],[0,1,-O*x,0],[O*y,-O*x,2*O**2*y**2-O*x*y-T,-1],[0,0,-1,0]])
    rh=-T-O*x*y-2*O**2*y**2
    Q=sp.sqrt(1-32*O**2); s=rh-(1-Q)**2/16*y**2; ch=-(1-Q)/4+sgn*4*sp.I*O
    C=sp.symbols('c1:5'); D=sp.symbols('D',positive=True)
    H=s**ch
    h=sp.zeros(4); h[0,0]=H; h[1,1]=-H; h[0,1]=h[1,0]=sp.I*H
    h[2,0]=h[0,2]=C[0]*y*H; h[2,1]=h[1,2]=C[1]*y*H; h[2,2]=C[2]*s*H+C[3]*y**2*H
    gi=g.inv().applyfunc(sp.simplify); R4=range(4)
    Ga=[[[sp.expand(sum(gi[i,l]*(sp.diff(g[l,j],X4[k])+sp.diff(g[l,k],X4[j])-sp.diff(g[j,k],X4[l])) for l in R4)/2) for k in R4] for j in R4] for i in R4]
    dh=[[[sp.diff(h[a,b],X4[e])-sum(Ga[m][e][a]*h[m,b]+Ga[m][e][b]*h[a,m] for m in R4) for e in R4] for b in R4] for a in R4] # nabla_e h_ab
    # delta Gamma^i_jk, delta Ric = nabla_i dG^i_jk - nabla_k dG^i_ij ; trace h = 0
    dG=[[[sum(gi[i,l]*(dh[l][j][k]+dh[l][k][j]-dh[j][k][l]) for l in R4)/2 for k in R4] for j in R4] for i in R4]
    def cov(i,j,k,e): return sp.diff(dG[i][j][k],X4[e])+sum(Ga[i][e][m]*dG[m][j][k]-Ga[m][e][j]*dG[i][m][k]-Ga[m][e][k]*dG[i][j][m] for m in R4)
    import random; random.seed(1)
    eqs=[]
    for t in range(3):
        pt={O:OV,x:sp.Rational(random.randint(1,9),10),y:sp.Rational(random.randint(1,9),10),T:-sp.Rational(random.randint(20,30),7)}
        for j in R4:
            for k in range(j,4):
                e=sum(cov(i,j,k,i)-cov(i,i,j,k) for i in R4)
                eqs.append(sp.expand(sp.N(e.subs(pt),30)))
    import mpmath as mp
    M=sp.Matrix([[sp.N(e.coeff(v)) for v in C] for e in eqs]); b=sp.Matrix([-e.subs({v:0 for v in C}) for e in eqs])
    MH=M.H; sol=(MH*M).inv()*(MH*b) if sp.Matrix(MH*M).rank()==4 else None
    res=None if sol is None else max(abs(complex(v)) for v in (M*sol-b)); print(' omega',OV,'sign',sgn,'constants',None if sol is None else [complex(v) for v in sol],'residual',res,' size of b',max(abs(complex(v)) for v in b))
print('Part 2. growing mode H=s2^chi, h=H(dx^2-dy^2+2i dx dy)+2y H(c1 dx+c2 dy)dz+(c3 s2+c4 y^2)H dz^2, c=1')
for sg,OV in((1,sp.Rational(1,9)),(1,sp.Rational(1,7)),(-1,sp.Rational(1,9))):
    num_check(sg,OV); o=float(OV); Q=(1-32*o*o)**.5; print('   2 om, (1-q)/4:',2*o,(1-Q)/4)
