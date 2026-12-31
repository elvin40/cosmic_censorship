# Exact checks of the transgression identity for homothetic vacuum metrics.
# F=dK/2, W=Riemann (vacuum). tau^{(1)}_{ab}=R_{abcd}F^{cd}, tau^{(2)}=R_{abcd}*F^{cd}, I1=F.F, I2=F.*F
import sympy as sp, itertools as it
R=sp.Rational
def geom(g,X,K,sm,sgn=1):
    n=range(4); gi=g.inv().applyfunc(sm); vol=sm(sp.sqrt(-g.det()))
    D=lambda f,i: sp.diff(f,X[i])
    G=[[[sm(sum(gi[a,d]*(D(g[d,b],c)+D(g[d,c],b)-D(g[b,c],d)) for d in n)/2) for c in n] for b in n] for a in n]
    Rup=[[[[sm(D(G[a][b][d],c)-D(G[a][b][c],d)+sum(G[a][c][e]*G[e][b][d]-G[a][d][e]*G[e][b][c] for e in n)) for d in n] for c in n] for b in n] for a in n]
    assert all(sm(sum(Rup[a][b][a][d] for a in n))==0 for b in n for d in n),'Ric'
    Kd=g*sp.Matrix(K); F=sp.Matrix(4,4,lambda a,b:(D(Kd[b],a)-D(Kd[a],b))/2)
    lie=sp.Matrix(4,4,lambda a,b: sum(K[c]*D(g[a,b],c)+g[c,b]*D(K[c],a)+g[a,c]*D(K[c],b) for c in n)-2*g[a,b]); assert lie.applyfunc(sm)==sp.zeros(4)
    Fm=(gi*F).applyfunc(sm)                    # F^a_b
    Fu=(gi*F*gi.T).applyfunc(sm)               # F^{ab}
    star=lambda U: sp.Matrix(4,4,lambda a,b: sm(vol*sum(sp.LeviCivita(a,b,c,d)*U[c,d] for c in n for d in n)/2)) # lower
    Fs=star(Fu); Fsu=(gi*Fs*gi.T).applyfunc(sm)
    # tau_{ab} = R_{cdab}F^{cd} = R^c_{dab} F_c^d
    lowmix=lambda U: (U*g).applyfunc(sm) # not used
    tau=lambda F_: sp.Matrix(4,4,lambda a,b: sm(sum(Rup[c][d][a][b]*(F_*gi)[c,d] for c in n for d in n)))
    t1,t2=tau(F),tau(Fs)
    dot=lambda U,V: sm(sum(U[a,b]*V[a,b] for a in n for b in n))
    I1,I2=dot(F,Fu),dot(F,Fsu)
    iK=lambda t:[sm(sum(K[a]*t[a,b] for a in n)) for b in n]
    r1=[sm(D(I1,b)/2-c*x) for c in(1,-1) for b,x in enumerate(iK(t1))]; r2=[sm(D(I2,b)/2-c*x) for c in(1,-1) for b,x in enumerate(iK(t2))]
    print(' dI = 2 s i_K tau : s=+1',all(x==0 for x in r1[:4]),all(x==0 for x in r2[:4]),' s=-1',all(x==0 for x in r1[4:]),all(x==0 for x in r2[4:]))
    # curvature squares: E = R_abcd R^abcd , P = R_abcd *R^abcd
    Rl=[[[[sm(sum(g[a,e]*Rup[e][b][c][d] for e in n)) for d in n] for c in n] for b in n] for a in n]
    def raise4(T):
        for s in range(4):
            T_={}
            for ix in it.product(n,repeat=4):
                T_[ix]=sum(gi[ix[s],e]*T[ix[:s]+(e,)+ix[s+1:]] for e in n if gi[ix[s],e]!=0)
            T=T_
        return T
    T={ix:Rl[ix[0]][ix[1]][ix[2]][ix[3]] for ix in it.product(n,repeat=4)}; U={k:sm(v) for k,v in raise4(T).items()}
    E=sm(sum(T[k]*U[k] for k in T))
    sR={(a,b,c,d): vol*sum(sp.LeviCivita(a,b,e,f)*U[(e,f,c,d)] for e in n for f in n)/2 for a,b,c,d in it.product(n,repeat=4)}
    # P = *R_{abcd} R^{abcd}; sR has cd up
    Rcd={(a,b,c,d): sum(gi[a,e]*gi[b,f]*Rl[e][f][c][d] for e in n for f in n) for a,b,c,d in it.product(n,repeat=4)}
    P=sm(sum(sR[k]*Rcd[k] for k in sR))
    out=[]
    for t,Q in((t1,P),(t2,E)):   # tau1=tr(R F) pairs with *R.R, tau2 with R.R
        ds={(a,b,c):sm(D(t[b,c],a)+D(t[c,a],b)+D(t[a,b],c)) for a,b,c in it.combinations(n,3)}
        rhs={k:sm(Q*vol*sum(K[e]*sp.LeviCivita(e,*k) for e in n)) for k in ds}
        out.append({sm(ds[k]/rhs[k]) if rhs[k]!=0 else ('0' if ds[k]==0 else 'BAD') for k in ds})
    print(' d tau = c * i_K(Q vol), ratio sets (tau1 with *R.R , tau2 with R.R):',out)
    print(' R.R =',sp.factor(E),' R.*R =',sp.factor(P),' I1=',I1,' I2=',I2)
    return dict(F=F,Fs=Fs,t1=t1,t2=t2,I1=I1,I2=I2,E=E,P=P)
t,x,y,z=sp.symbols('t x y z',positive=True)
for p in ((R(-1,3),R(2,3),R(2,3)),(R(-2,7),R(3,7),R(6,7))):
    print('Kasner',p); g=sp.diag(-1,*[t**(2*q) for q in p]); geom(g,[t,x,y,z],[t]+[(1-q)*v for q,v in zip(p,(x,y,z))],lambda f: sp.powsimp(sp.expand(sp.simplify(f))))
print('axisymmetric twisted family (rational form of MODULI 4.2)')
q,r,s=sp.symbols('q r s',positive=True); ep=R(1,2)
G=q**2+ep**2*r**4; H=q+ep**2*r**2; A=ep*r**2*q*(r**2-q)/H
J=sp.Matrix([[1/(2*sp.sqrt(q)),0,0,0],[0,1,0,0],[0,0,1,0],[ep/(2*q),0,0,1]]); th=sp.Matrix([0,0,1,A]); dp=sp.Matrix([0,0,0,1])
gm=G*sp.diag(-1,1,0,0)+(H/G)*th*th.T+(r**2*q*G/H)*dp*dp.T
g=(J.T*gm*J).applyfunc(lambda f: sp.factor(sp.simplify(f)))
geom(g,[q,r,z,s],[R(2,3)*q,r/3,R(4,3)*z,-ep/3],lambda f: sp.factor(sp.cancel(sp.together(f))) if not f.has(sp.sqrt) else sp.factor(sp.simplify(f)))
