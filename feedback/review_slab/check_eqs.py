"""Independent check of (T) and Lemma 1 of SLAB_FULL.md on random NON-vacuum double-null metrics:
each null-structure identity must equal a universal constant times a Ricci component.
Coordinates (u,v,x,y); g=-4 Om^2 du dv + gam_AB(dth^A-b^A dv)(dth^B-b^B dv). Exact rational jets at one point."""
import sympy as sp, random
u,v,x,y=X=sp.symbols('u v x y'); th=(x,y); R=sp.Rational; Z={c:0 for c in X}
def poly(c0):
    p=R(c0)
    for i in range(4):
        p+=R(random.randint(-5,5),7)*X[i]
        for j in range(i,4): p+=R(random.randint(-5,5),7)*X[i]*X[j]
    return p
def run(seed):
    random.seed(seed)
    ph=poly(0); O2=sp.exp(2*ph); b=[poly(0),poly(0)]
    f=poly(0); gam=sp.Matrix([[poly(2),f],[f,poly(3)]]); gi=gam.inv(); d=sp.diff
    at=lambda e: sp.nsimplify(sp.simplify(sp.sympify(e).subs(Z)))
    # full 4-metric and Ricci at the point
    g=sp.zeros(4); g[0,1]=g[1,0]=-2*O2
    for A in range(2):
        for B in range(2):
            g[2+A,2+B]=gam[A,B]; g[1,1]+=gam[A,B]*b[A]*b[B]
            g[1,2+A]-=gam[A,B]*b[B]; g[2+A,1]-=gam[A,B]*b[B]
    g0=g.subs(Z); h=g0.inv()
    D1=[[[at(d(g[i,j],X[k])) for k in range(4)] for j in range(4)] for i in range(4)]
    D2=[[[[at(d(g[i,j],X[k],X[l])) for l in range(4)] for k in range(4)] for j in range(4)] for i in range(4)]
    G=[[[sum(h[a,e]*(D1[e][m][n]+D1[e][n][m]-D1[m][n][e]) for e in range(4))/2 for n in range(4)] for m in range(4)] for a in range(4)]
    low=[[[ (D1[e][m][n]+D1[e][n][m]-D1[m][n][e])/2 for n in range(4)] for m in range(4)] for e in range(4)]
    def Rie(a,b_,c,e): # R_{a b c e} = g(R(d_c,d_e)d_b,d_a)
        s=(D2[a][e][b_][c]+D2[b_][c][a][e]-D2[a][c][b_][e]-D2[b_][e][a][c])/2
        return s+sum(low[p][b_][c]*G[p][a][e]-low[p][b_][e]*G[p][a][c] for p in range(4))
    Ric=lambda m,n: sp.simplify(sum(h[a,c]*Rie(a,m,c,n) for a in range(4) for c in range(4)))
    # sphere quantities
    L=lambda F: d(F,v)+sum(b[C]*d(F,th[C]) for C in range(2))
    chb=gam.applyfunc(lambda e:d(e,u)/2)
    Xx=sp.Matrix(2,2,lambda A,B:(L(gam[A,B])+sum(gam[A,C]*d(b[C],th[B])+gam[B,C]*d(b[C],th[A]) for C in range(2)))/2) # Om^2 chi
    dph=[d(ph,t) for t in th]
    diff=[sum(gam[A,B]*d(b[B],u) for B in range(2))/(2*O2) for A in range(2)]  # eta-etab
    eta=[dph[A]+diff[A]/2 for A in range(2)]; etb=[dph[A]-diff[A]/2 for A in range(2)]
    Gs=[[[sum(gi[C,E]*(d(gam[E,A],th[B])+d(gam[E,B],th[A])-d(gam[A,B],th[E])) for E in range(2))/2 for B in range(2)] for A in range(2)] for C in range(2)]
    cov=lambda w: sp.Matrix(2,2,lambda A,B: d(w[B],th[A])-sum(Gs[C][A][B]*w[C] for C in range(2)))
    tr=lambda T: sum(gi[A,B]*T[A,B] for A in range(2) for B in range(2))
    dot=lambda p,q: sum(gi[A,B]*p[A]*q[B] for A in range(2) for B in range(2))
    # Gauss curvature
    Rs=lambda a,b_,c,e: d(Gs[a][e][b_],th[c])-d(Gs[a][c][b_],th[e])+sum(Gs[a][c][p]*Gs[p][e][b_]-Gs[a][e][p]*Gs[p][c][b_] for p in range(2))
    K=sum(gam[0,a]*Rs(a,1,0,1) for a in range(2))/gam.det()
    trX,trb=tr(Xx),tr(chb); hat=lambda T:T-gam*tr(T)/2; gm0=gam.subs(Z)
    RAB=sp.Matrix(2,2,lambda A,B:Ric(2+A,2+B)); trR=tr(sp.Matrix(RAB)); O0=1
    e1=at(d(trX,u)+trb*trX-2*O2*(-K+tr(cov(eta))+dot(eta,eta)))
    e1b=at(L(trb)+trb*trX-2*O2*(-K+tr(cov(etb))+dot(etb,etb)))
    r1=sp.simplify(e1/at(trR)); r1b=sp.simplify(e1b/at(trR))
    Xh,cbh=hat(Xx),hat(chb); ee=sp.Matrix(2,2,lambda A,B:eta[A]*eta[B])
    n3=Xh.diff(u)-chb*gi*Xh-Xh*gi*chb
    sym=cov(eta)+cov(eta).T
    E=n3+trb*Xh/2+trX*cbh/2-O2*(sym-gam*tr(sym)/2+2*ee-gam*tr(ee))
    # n3 of a trace-free tensor is trace-free; pure-trace products Xh.cbh drop from the hat part
    E=hat(E).applyfunc(at); Rh=(RAB-gam*tr(RAB)/2).applyfunc(at)
    r2=[sp.simplify(E[i]/Rh[i]) for i in (0,1,3)]
    # L eta + X.(eta-etab) + Om^2 beta with Codazzi beta = Ricci_{4A}-type component
    divXh=[sum(gi[C,D_]*(d(Xh[C,A],th[D_])-sum(Gs[P][D_][C]*Xh[P,A]+Gs[P][D_][A]*Xh[C,P] for P in range(2))) for C in range(2) for D_ in range(2)) for A in range(2)]
    # chi=X/Om^2:  Om^2 beta = 1/2 d trX - div Xh - eta.(X-trX) + 2 dph.Xh - dph trX
    sh=Xx*gi
    con=lambda T,w:[sum(T[A,B]*gi[B,C]*w[C] for B in range(2) for C in range(2)) for A in range(2)]
    a1,a2=con(Xx,eta),con(Xh,dph)
    beta=[d(trX,th[A])/2-divXh[A]-a1[A]+trX*eta[A]+2*a2[A]-dph[A]*trX for A in range(2)]
    a3=con(Xx,diff)
    # nabla_L eta (Om^2 nabla_4) = Lie_L eta - X.eta
    Le=[L(eta[A])+sum(eta[C]*d(b[C],th[A]) for C in range(2))-a1[A] for A in range(2)]
    vec=[at(Le[A]+a3[A]+beta[A]) for A in range(2)]
    Ric4=[at(sum(1*[Ric(1,2+A)]))+sum(at(b[C])*Ric(2+C,2+A) for C in range(2)) for A in range(2)]
    r3=[sp.simplify(vec[A]/Ric4[A]) for A in range(2)]
    # Lemma 1: F_{uA}=d_u Gam - nabla_A chb^# must be curl chb (antisymmetric, no chi)
    cbu=gi*chb
    ok=True
    for A in range(2):
        F=sp.Matrix(2,2,lambda B,C: d(Gs[B][A][C],u)-(d(cbu[B,C],th[A])+sum(Gs[B][A][P]*cbu[P,C]-Gs[P][A][C]*cbu[B,P] for P in range(2))))
        Fl=(gam*F).applyfunc(at); ok&=sp.simplify(Fl+Fl.T)==sp.zeros(2)
    return r1,r1b,r2,r3,ok
if __name__=="__main__":
    out=[run(s) for s in (1,2)]
    for o in out: print("trX/trRic, trchb/trRic, Xhat/Richat, eta-eq/Ric_LA, F_uA antisymmetric:",o)
    assert out[0]==out[1] and out[0][4] and len(set(out[0][2]))==1 and len(set(out[0][3]))==1
    print("OK: ratios are universal constants, so all four equations hold in vacuum")
