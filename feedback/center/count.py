"""Weyl fields (E,B) of the linearized vacuum equations, homogeneous of degree -2, regular on x=0:
polynomials of degree <=n in y=x/t. Dimension predicted: sum_{L=2}^{n+2} 2(2L+1)."""
import sympy as sp, itertools
t=sp.symbols('t'); X=sp.symbols('x y z')
def dim(n):
    mons=[m for m in itertools.product(range(n+1),repeat=3) if sum(m)<=n]
    un=[];F=[]
    for f in range(2):
        M=sp.zeros(3)
        for i,j in ((0,0),(0,1),(0,2),(1,1),(1,2)):
            e=0
            for m in mons:
                s=sp.Symbol(f'u{len(un)}');un.append(s)
                e+=s*X[0]**m[0]*X[1]**m[1]*X[2]**m[2]*t**(-2-sum(m))
            M[i,j]=M[j,i]=e
        M[2,2]=-M[0,0]-M[1,1];F.append(M)
    curl=lambda M:sp.Matrix(3,3,lambda i,j:sum(sp.LeviCivita(i,a,b)*sp.diff(M[b,j],X[a]) for a in range(3) for b in range(3)))
    E,B=F;eq=[]
    for M in F: eq+=[sum(sp.diff(M[i,j],X[i]) for i in range(3)) for j in range(3)]
    eq+=list(sp.diff(E,t)-curl(B))+list(sp.diff(B,t)+curl(E))
    rows=[]
    for q in eq:
        q=sp.expand(q.subs(t,1).doit())      # t-dependence is fixed by degree
        if q==0: continue
        for m,c in sp.Poly(q,*X).terms():
            if sum(m)<=n-1: rows.append(c)   # orders not affected by the truncation
    A,_=sp.linear_eq_to_matrix(rows,un) if rows else (sp.zeros(1,len(un)),0)
    from sympy.polys.matrices import DomainMatrix
    return len(un)-DomainMatrix.from_Matrix(A).to_field().rank()
for n in range(4):
    d=dim(n); p=sum(2*(2*L+1) for L in range(2,n+3)); print(n,d,p); assert d==p
