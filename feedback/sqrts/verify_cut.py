"""Exact check of the certificate cert_cut.json for the one-cone inequality of SQRTS.md Section 3. Uses sympy only; shares no code with the search.
States on [0,1] after scaling with d: U=int G, b=int J, p=int G^2-U^2, m=int J^2, s0=int t^2G^2, s1=int tG^2 (G=gamma, J=int_0^t G), g=G(1), r=a/d."""
import json,sympy as sp
from sympy import Rational as Q
U,b,g,p,m,s0,s1,r=S=sp.symbols('U b g p m s0 s1 r');loc={str(x):x for x in S}
P=lambda e:sp.Poly(e,*S,domain='QQ')
# 1. moment matrix of (tG, G, J, 1): check on a general cubic G with symbolic coefficients
T=sp.Matrix([[s0,s1,(U**2-m)/2,U-b],[s1,p+U**2,U**2/2,U],[(U**2-m)/2,U**2/2,m,b],[U-b,U,b,1]])
t,D=sp.symbols('t D');c=sp.symbols('c0:4');G=sum(c[i]*t**i for i in range(4));J=sp.integrate(G,(t,0,t));I=lambda f:sp.integrate(sp.expand(f),(t,0,1))
val={U:I(G),b:I(J),p:I(G**2)-I(G)**2,m:I(J**2),s0:I(t**2*G**2),s1:I(t*G**2)}
f=(t*G,G,J,sp.Integer(1));assert all(sp.expand(I(f[i]*f[j])-T[i,j].subs(val,simultaneous=True))==0 for i in range(4) for j in range(4))
# 2. d*d/dd of the scaled states: check on the same G with interval [0,D]
ID=lambda f:sp.integrate(sp.expand(f),(t,0,D));GD=G.subs(t,D)
raw={U:ID(G)/D,b:ID(J)/D**2,p:ID(G**2)/D-ID(G)**2/D**2,m:ID(J**2)/D**3,s0:ID(t**2*G**2)/D**3,s1:ID(t*G**2)/D**2}
dot={U:g-U,b:U-2*b,p:(g-U)**2-p,m:U**2-3*m,s0:g**2-3*s0,s1:g**2-2*s1}
full=dict(raw);full[g]=GD
assert all(sp.expand(D*sp.diff(raw[x],D)-dot[x].subs(full,simultaneous=True))==0 for x in raw)
print('moment matrix and flow: ok')
# 3. targets
C=json.load(open('cert_cut.json'));v=[0,0,0]
for i,M,q in C['v']: v[i]+=Q(q)*sp.sympify(M,locals=loc)
assert P(v[0]).coeff_monomial(s1*p)==0
fl=lambda e:sum(sp.diff(e,x)*dot[x] for x in dot);dl=s0-m
inner=[p*(s0+U**2-m)+U**4/2,2*p*(s1-U*b),p**2];L1=p*(p+2*s1-b**2/8-U*b)
tar={'D':sum(r**i*(inner[i]+(3-i)*v[i]+fl(v[i])) for i in range(3)),'A':dl*p-v[0]+r*(L1-v[1])+r**2*(p**2-v[2]),'B':dl*(p+Q(3,4)*U**2)-v[0]+r*(L1-v[1])+r**2*(p**2-v[2])}
allowed={'D':[sp.Integer(1),p,m,s0,s1,(g-U)**2],'A':[sp.Integer(1),p,m,s0,s1,dl],'B':[sp.Integer(1),p,m,s0,s1,-dl]}
tot={k:P(0) for k in tar};mn=1
for q in C['gram']:
    z=sp.sympify(q['mult'],locals=loc);assert any(sp.expand(z-a)==0 for a in allowed[q['case']]) and q['rpow'] in (0,1)
    E=[sp.Matrix([sp.sympify(x,locals=loc) for x in e[0]])*r**e[1] for e in q['basis']];n=len(E);it=iter(q['upper']);A=sp.zeros(n)
    for i in range(n):
        for j in range(i,n): A[i,j]=A[j,i]=Q(next(it))
    M=[[x for x in A.row(i)] for i in range(n)]   # exact elimination: all pivots > 0
    for k in range(n):
        assert M[k][k]>0;mn=min(mn,float(M[k][k]))
        for i in range(k+1,n):
            w=M[i][k]/M[k][k];M[i]=[x-w*y for x,y in zip(M[i],M[k])]
    acc=P(0)
    for i in range(n):
        TE=T*E[i]
        for j in range(i,n): acc+=P((E[j].T*TE)[0])*(A[i,j]*(1 if i==j else 2))
    tot[q['case']]+=P(z*r**q['rpow'])*acc
for k in tar: assert (P(tar[k])-tot[k]).is_zero;print('identity',k,': exact')
print('all Gram matrices positive definite, smallest pivot',mn);print('v2 =',v[2])
