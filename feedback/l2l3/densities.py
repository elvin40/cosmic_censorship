"""Exact densities in vacuum. X^a = al*R^{acbd}T_d V_cb + be*Z^a, V_ab = nabla_a T_b, T any unit timelike field.
Solve al, be from div X = |E|^2-|B|^2 at random points, then test on other metrics and other T (mpmath, 50 digits)."""
import sympy as sp, mpmath as mp, itertools, random
mp.mp.dps = 50; random.seed(1)
def perm_sign(p): return sp.LeviCivita(*p)
EPS = {p: int(perm_sign(p)) for p in itertools.permutations(range(4))}
R4 = range(4)
def build(g, x, Tcov):
    gi = g.inv(); sg = sp.sqrt(-g.det())
    G = [[[sum(gi[a,d]*(g[d,b].diff(x[c])+g[d,c].diff(x[b])-g[b,c].diff(x[d])) for d in R4)/2 for c in R4] for b in R4] for a in R4]
    Rm = [[[[G[a][b][d].diff(x[c])-G[a][b][c].diff(x[d])+sum(G[a][c][e]*G[e][b][d]-G[a][d][e]*G[e][b][c] for e in R4)
             for d in R4] for c in R4] for b in R4] for a in R4]
    n2 = -sum(gi[a,b]*Tcov[a]*Tcov[b] for a in R4 for b in R4)
    T = [t/sp.sqrt(n2) for t in Tcov]
    dT = [[T[b].diff(x[a]) for b in R4] for a in R4]
    flat = list(g)+list(gi)+[sg]+T+[G[a][b][c] for a in R4 for b in R4 for c in R4]+[Rm[a][b][c][d] for a in R4 for b in R4 for c in R4 for d in R4]+[dT[a][b] for a in R4 for b in R4]
    return sp.lambdify(x, flat, 'mpmath', cse=True)
def fields(f, pt):
    v = f(*pt); it = iter(v); tk = lambda n: [next(it) for _ in range(n)]
    g = mp.matrix(4,4); gi = mp.matrix(4,4)
    for M in (g, gi):
        for a in R4:
            for b in R4: M[a,b] = next(it)
    sg = next(it); T = tk(4)
    G = [[tk(4) for _ in R4] for _ in R4]; Ru = [[[tk(4) for _ in R4] for _ in R4] for _ in R4]
    dT = [tk(4) for _ in R4]
    V = [[dT[a][b]-sum(G[c][a][b]*T[c] for c in R4) for b in R4] for a in R4]
    Tu = [sum(gi[a,b]*T[b] for b in R4) for a in R4]
    Rd = [[[[sum(g[a,e]*Ru[e][b][c][d] for e in R4) for d in R4] for c in R4] for b in R4] for a in R4]
    def up1(X,k):   # raise index k of rank-4
        r = [[[[mp.mpf(0)]*4 for _ in R4] for _ in R4] for _ in R4]
        for i in itertools.product(R4, repeat=4):
            s = 0
            for e in R4:
                j = list(i); j[k] = e
                if gi[i[k],e] != 0: s += gi[i[k],e]*X[j[0]][j[1]][j[2]][j[3]]
            r[i[0]][i[1]][i[2]][i[3]] = s
        return r
    RU = Rd
    for k in R4: RU = up1(RU,k)
    # left dual, eps_{abcd} = sg*[abcd]
    Sd = [[[[mp.mpf(0)]*4 for _ in R4] for _ in R4] for _ in R4]; Ruu = up1(up1(Rd,0),1)
    for a,b,c,d in itertools.product(R4, repeat=4):
        Sd[a][b][c][d] = sum(sg*EPS[p]*Ruu[p[2]][p[3]][c][d] for p in EPS if p[0]==a and p[1]==b)/2
    E = [[sum(Rd[a][c][b][d]*Tu[c]*Tu[d] for c in R4 for d in R4) for b in R4] for a in R4]
    B = [[sum(Sd[a][c][b][d]*Tu[c]*Tu[d] for c in R4 for d in R4) for b in R4] for a in R4]
    dot = lambda P,Q: sum(gi[a,c]*gi[b,d]*P[a][b]*Q[c][d] for a in R4 for b in R4 for c in R4 for d in R4 if gi[a,c]!=0 and gi[b,d]!=0)
    RR = sum(Rd[a][b][c][d]*RU[a][b][c][d] for a,b,c,d in itertools.product(R4,repeat=4))
    SR = sum(Sd[a][b][c][d]*RU[a][b][c][d] for a,b,c,d in itertools.product(R4,repeat=4))
    X1 = [sum(RU[a][c][b][d]*T[d]*V[c][b] for c in R4 for b in R4 for d in R4) for a in R4]
    Vm = [[sum(V[b][e]*gi[e,f] for e in R4) for f in R4] for b in R4]   # V_b^f
    # Z^a = (1/6) eps^{abcd} eps_{efgh} T^e V_b^f V_c^g V_d^h ; eps^{..} = -[..]/sg
    Z = [mp.mpf(0)]*4
    for p,s in EPS.items():
        for q,t in EPS.items():
            Z[p[0]] += -s*t*Tu[q[0]]*Vm[p[1]][q[1]]*Vm[p[2]][q[2]]*Vm[p[3]][q[3]]/6
    # Chern-Simons current of the Levi-Civita connection in the coordinate frame
    return dict(sg=sg, e2=dot(E,E), b2=dot(B,B), eb=dot(E,B), RR=RR, SR=SR, X1=X1, Z=Z, G=G, Ru=Ru)
def div(f, pt, key):
    h = mp.mpf(10)**(-12); s = 0; sg0 = fields(f,pt)['sg']
    for a in R4:
        P = list(pt); M = list(pt); P[a]+=h; M[a]-=h
        A = fields(f,P); C = fields(f,M); s += (A['sg']*cur(A,key)[a]-C['sg']*cur(C,key)[a])/(2*h)
    return s/sg0
def cur(F,key):
    if key!='CS': return F[key]
    G, Ru = F['G'], F['Ru']; Y=[mp.mpf(0)]*4
    # tr(w d w + 2/3 w^3) = tr(w R - 1/3 w^3); w_b = G[.][b][.]
    W = [mp.matrix([[G[i][b][j] for j in R4] for i in R4]) for b in R4]
    tr = lambda M: sum(M[i,i] for i in R4)
    for p,s in EPS.items():
        a,b,c,d = p
        Rcd = mp.matrix([[Ru[i][j][c][d] for j in R4] for i in R4])
        Y[a] += -s*(tr(W[b]*Rcd)/2 - tr(W[b]*W[c]*W[d])/3)/F['sg']
    return Y
q = sp.Rational
t,r,th,ph = sp.symbols('t r th ph', positive=True); u,v,x_,y_ = sp.symbols('u v x_ y_')
M,N = q(1), q(1,2)
fT = lambda a,b,c: [-1, (sp.sin(a)+b)/5, sp.cos(b+c)/7, a*c/9]
D = r**2-2*M*r-N**2; S = r**2+N**2; c1 = [1,0,0,2*N*sp.cos(th)]
tn = sp.zeros(4)
for a in R4:
    for b in R4: tn[a,b] = -D/S*c1[a]*c1[b]
tn[1,1]+=S/D; tn[2,2]+=S; tn[3,3]+=S*sp.sin(th)**2
sch = sp.diag(-(1-2/r),1/(1-2/r),r**2,r**2*sp.sin(th)**2)
pp = sp.Matrix([[ (x_**2-y_**2)*sp.cos(u)+x_*y_*u,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]])
ka = lambda a,b,c: sp.diag(-1,t**(2*a),t**(2*b),t**(2*c))
cases = {
 'Kasner(-1,2,2)/3, T=dt': (ka(q(-1,3),q(2,3),q(2,3)),(t,x_,y_,u),[-1,0,0,0],(1.3,.2,.4,.7)),
 'Kasner(-2,3,6)/7, tilted T': (ka(q(-2,7),q(3,7),q(6,7)),(t,x_,y_,u),fT(x_,y_,t),(1.3,.2,.4,.7)),
 'Schwarzschild exterior, static T': (sch,(t,r,th,ph),[-1,0,0,0],(.3,5.1,.9,.2)),
 'Schwarzschild exterior, tilted T': (sch,(t,r,th,ph),[-1,sp.sin(t+th)/5,r*sp.cos(ph)/6,r*sp.sin(th)*sp.sin(r)/7],(.3,5.1,.9,.2)),
 'Schwarzschild interior, T=dr': (sch,(t,r,th,ph),[0,-1,0,0],(.3,0.7,.9,.2)),
 'Taub-NUT, tilted T': (tn,(t,r,th,ph),[-1,sp.sin(t+th)/9,r*sp.cos(ph)/8,-2*N*sp.cos(th)+r*sp.sin(th)*sp.sin(r)/9],(.3,5.1,.9,.2)),
 'plane wave, tilted T': (pp,(u,v,x_,y_),[-1,-1,sp.sin(u*x_)/5,sp.cos(v)/6],(.3,.2,.4,.1)),
}
built = {k:(build(g,x,[sp.sympify(s) for s in T]),[mp.mpf(str(z)) for z in p]) for k,(g,x,T,p) in cases.items()}
data = {}
for k,(f,p) in built.items():
    F = fields(f,p); data[k] = (F, div(f,p,'X1'), div(f,p,'Z'), div(f,p,'CS'))
A = list(data.values()); k2 = list(data)
F1,F2 = data[k2[1]], data[k2[3]]
sol = mp.lu_solve(mp.matrix([[F1[1],F1[2]],[F2[1],F2[2]]]), mp.matrix([F1[0]['e2']-F1[0]['b2'],F2[0]['e2']-F2[0]['b2']]))
print('fit: alpha, beta =', mp.nstr(sol.T,15))
al,be = mp.nint(sol[0]*12)/12, mp.nint(sol[1]*12)/12
nz = [d for d in A if abs(d[0]['eb'])>1e-12]; csc = nz[0][0]['eb']/nz[0][3]; csc = mp.nint(csc*64)/64
print('rational values:', al, be, ' E.B = c*div CS, c =', csc)
for k,(F,d1,dz,dc) in data.items():
    err = al*d1+be*dz-(F['e2']-F['b2'])
    print(f"{k:36s} |E|2={mp.nstr(F['e2'],8)} |B|2={mp.nstr(F['b2'],8)} E.B={mp.nstr(F['eb'],8)} | RR-8(E2-B2)={mp.nstr(F['RR']-8*(F['e2']-F['b2']),3)}"
          f" *RR/E.B={mp.nstr(F['SR']/F['eb'],8) if abs(F['eb'])>1e-12 else '-'} | div X err={mp.nstr(err,3)} | c*divCS err={mp.nstr(csc*dc-F['eb'],3)}")
    assert abs(err)<1e-15 and abs(csc*dc-F['eb'])<1e-15
# components of X in the frame of T: Kasner, T = dt: X^0 = al*R^{0cb0..} -> report
F = data[k2[0]][0]; print('Kasner T-component: X^0 sqrt(g) =', mp.nstr((al*F['X1'][0]+be*F['Z'][0])*F['sg'],15), ' t =',1.3)
