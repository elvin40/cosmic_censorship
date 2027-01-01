"""T^2-symmetric vacuum plane waves: metric, second Killing field, orbit area, twist, curvature invariants."""
import sympy as sp
x,y,z,T=X4=sp.symbols('x y z T',real=True); om,c=sp.symbols('omega c',positive=True); a,ph,e0,e1,e2=sp.symbols('a phi e0 e1 e2',real=True)
def metric(qxx,qxy,qyy):
    q=qxx*x**2+2*qxy*x*y+qyy*y**2
    g=sp.zeros(4); g[0,0]=g[1,1]=1; g[0,2]=g[2,0]=om*y; g[1,2]=g[2,1]=-om*x
    g[2,2]=om**2*(x**2+y**2)+q-c*T; g[2,3]=g[3,2]=-1; return g
def geom(g):
    gi=g.inv().applyfunc(sp.simplify); n=4; R=range(4)
    Ga=[[[sum(gi[i,l]*(sp.diff(g[l,j],X4[k])+sp.diff(g[l,k],X4[j])-sp.diff(g[j,k],X4[l])) for l in R)/2 for k in R] for j in R] for i in R]
    Rm=[[[[sp.diff(Ga[i][j][l],X4[k])-sp.diff(Ga[i][j][k],X4[l])+sum(Ga[i][k][m]*Ga[m][j][l]-Ga[i][l][m]*Ga[m][j][k] for m in R) for l in R] for k in R] for j in R] for i in R]
    Ric=sp.Matrix(4,4,lambda j,l:sp.simplify(sum(Rm[i][j][i][l] for i in R)))
    low=[[[[sp.simplify(sum(g[i,m]*Rm[m][j][k][l] for m in R)) for l in R] for k in R] for j in R] for i in R]
    return gi,Ga,Ric,low
p,r,s=sp.symbols('p r s')
g=metric(p,r,s); gi,Ga,Ric,low=geom(g); print('Ric',Ric)
g=metric(p,r,-p); gi,Ga,Ric,low=geom(g); print('traceless q: Ric',Ric)
R4=range(4); up=lambda M:M
# Kretschmann
def raise4(L):
    import itertools
    nz={k:L[k[0]][k[1]][k[2]][k[3]] for k in itertools.product(R4,repeat=4) if L[k[0]][k[1]][k[2]][k[3]]!=0}
    return sp.simplify(sum(v*v2*gi[k[0],m[0]]*gi[k[1],m[1]]*gi[k[2],m[2]]*gi[k[3],m[3]] for k,v in nz.items() for m,v2 in nz.items()))
print('Kretschmann',raise4(low),' nonzero Riemann:',{(i,j,k,l):low[i][j][k][l] for i in R4 for j in range(i) for k in R4 for l in range(k) if low[i][j][k][l]!=0})
# second Killing field Y=(1,0,0,e0+e1 x+e2 y) (direction fixed by rotating q)
Yv=sp.Matrix([1,0,0,e0+e1*x+e2*y]); Sv=sp.Matrix([0,0,1,0])
L=sp.Matrix(4,4,lambda i,j:sp.expand(sum(Yv[m]*sp.diff(g[i,j],X4[m])+g[m,j]*sp.diff(Yv[m],X4[i])+g[i,m]*sp.diff(Yv[m],X4[j]) for m in R4)))
eqs=set()
for v in L: eqs|=set(sp.Poly(v,x,y,T).coeffs()) if v!=0 else set()
sol=sp.solve(list(eqs),[e0,e1,e2,p,r],dict=True); print('Killing eqs',eqs,'\nsol',sol)
sol=sol[0]; g=g.subs(sol).applyfunc(sp.simplify); gi=g.inv().applyfunc(sp.simplify); Yv=Yv.subs(sol)
dot=lambda a,b:sp.expand((a.T*g*b)[0]); SS,SY,YY=dot(Sv,Sv),dot(Sv,Yv),dot(Yv,Yv); A=sp.factor(SS*YY-SY**2)
dA=sp.Matrix([sp.diff(A,v) for v in X4]); print('|Y|^2',YY,' S.Y',SY,' R^2=',A,' |grad R^2|^2=',sp.factor((dA.T*gi*dA)[0]))
def twist(V): # eps(S,Y,dV)
    f=g*V; tot=0
    for i in R4:
        for j in R4:
            for k in R4:
                for l in R4:
                    eps=sp.LeviCivita(i,j,k,l)
                    if eps: tot+=eps*(g*Sv)[i]*(g*Yv)[j]*sp.diff(f[l],X4[k])
    return sp.simplify(tot)   # sqrt(-det g)=1
print('det',sp.simplify(g.det()),' twist constants c_S,c_Y =',twist(Sv),twist(Yv))
