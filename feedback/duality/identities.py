"""Algebra of the two densities in a null frame; complex Chern-Simons form; variation identities; balance on Kasner; sigma-model control."""
import sympy as sp, itertools
from sympy.combinatorics import Permutation
R=range(4)
# A. null decomposition. e0=T,e1,e2,e3=N; L=e0+e3, Lb=e0-e3
v=sp.symbols('v0:10',real=True)
E=sp.Matrix([[v[0],v[1],v[2]],[v[1],v[3],v[4]],[v[2],v[4],-v[0]-v[3]]]); B=sp.Matrix([[v[5],v[6],v[7]],[v[6],v[8],v[9]],[v[7],v[9],-v[5]-v[8]]])
lc=sp.LeviCivita
def Wd(a,b,c,d):
    if a==b or c==d: return 0
    if b==0: return -Wd(b,a,c,d)
    if d==0: return -Wd(a,b,d,c)
    if a==0 and c==0: return E[b-1,d-1]
    if a==0: return -sum(lc(c-1,d-1,k)*B[k,b-1] for k in range(3))
    if c==0: return -sum(lc(a-1,b-1,k)*B[k,d-1] for k in range(3))
    return -sum(lc(a-1,b-1,k)*lc(c-1,d-1,l)*E[k,l] for k in range(3) for l in range(3))
eta=[-1,1,1,1]
assert all(sp.expand(sum(eta[a]*Wd(a,b,a,d) for a in R))==0 for b in R for d in R)
assert all(sp.expand(Wd(0,1,2,3)+Wd(0,2,3,1)+Wd(0,3,1,2))==0 for _ in [0])
sq=sp.expand(sum(eta[a]*eta[b]*eta[c]*eta[d]*Wd(a,b,c,d)**2 for a in R for b in R for c in R for d in R))
I=sum(q**2 for q in E)-sum(q**2 for q in B); JJ=sum(E[i]*B[i] for i in range(9))
print('A |W|^2=8(|E|^2-|B|^2):',sp.expand(sq-8*I)==0)
Lv=[1,0,0,1]; Lb=[1,0,0,-1]; ev=[[0,1,0,0],[0,0,1,0]]
def W4(a,b,c,d): return sp.expand(sum(a[i]*b[j]*c[k]*d[l]*Wd(i,j,k,l) for i in R for j in R for k in R for l in R if a[i]*b[j]*c[k]*d[l]!=0))
al=sp.Matrix(2,2,lambda A,Q:W4(ev[A],Lv,ev[Q],Lv)); ab=sp.Matrix(2,2,lambda A,Q:W4(ev[A],Lb,ev[Q],Lb))
be=[W4(ev[A],Lv,Lb,Lv)/2 for A in(0,1)]; bb=[W4(ev[A],Lb,Lb,Lv)/2 for A in(0,1)]; rh=W4(Lb,Lv,Lb,Lv)/4; si=W4(ev[0],ev[1],Lb,Lv)/2
st=lambda M: sp.Matrix(2,2,lambda A,Q: sum(sp.LeviCivita(A,C)*M[C,Q] for C in(0,1)))
dot=lambda M,N: sum(M[i]*N[i] for i in range(4)); 
c=sp.symbols('c1:4'); 
def fit(target,terms):
    s=sp.solve(sp.Poly(sp.expand(target-sum(a*b for a,b in zip(c,terms))),*v).coeffs(),c,dict=True); return s
print('A I = c1 rho^2+c2 sigma^2..: first fit with (rho^2-sigma^2, alpha.alphab, beta.betab):',fit(I,[rh**2-si**2,dot(al,ab),be[0]*bb[0]+be[1]*bb[1]]))
print('A J fit with (rho sigma, *alpha.alphab, *beta.betab):',fit(JJ,[rh*si,dot(st(al),ab),be[1]*bb[0]-be[0]*bb[1]]))
# B. complex Chern-Simons 3-form in a (boosted) frame. A^i = 1/2 eps_ijk w_jk + s i w_0i ; F^i F^i vs (E+iB)^2 vol
t,x,y,z,e=sp.symbols('t x y z e',real=True); X=(t,x,y,z)
def wedge(f,g):
    out={}
    for a,q in f.items():
        for b,r in g.items():
            if set(a)&set(b): continue
            m=a+b; s=Permutation([sorted(m).index(k) for k in m]).signature(); k=tuple(sorted(m)); out[k]=out.get(k,0)+s*q*r
    return out
def d(f):
    out={}
    for a,q in f.items():
        for m in R:
            if m in a: continue
            dq=sp.diff(q,X[m])
            if dq==0: continue
            mm=(m,)+a; k=tuple(sorted(mm)); s=Permutation([k.index(i) for i in mm]).signature(); out[k]=out.get(k,0)+s*dq
    return out
def add(*fs):
    o={}
    for s,f in fs:
        for k,q in f.items(): o[k]=o.get(k,0)+s*q
    return o
def conn(C):
    Ci=C.inv(); de=[d({(m,):C[a,m] for m in R}) for a in R]
    cc=[[[eta[a]*sum(de[a].get((min(m,n),max(m,n)),0)*(1 if m<n else -1)*Ci[m,b]*Ci[n,k] for m in R for n in R if m!=n) for k in R] for b in R] for a in R]
    w=[[[(cc[a][b][k]-cc[b][a][k]-cc[k][a][b])/2 for k in R] for b in R] for a in R]
    return [[{(m,):sp.simplify(sum(w[a][b][k]*C[k,m] for k in R)) for m in R} for b in R] for a in R]
def cs(C):
    w=conn(C); A=[add((sp.Integer(1),w[2][3]),(sp.I,w[0][1])),add((1,w[3][1]),(sp.I,w[0][2])),add((1,w[1][2]),(sp.I,w[0][3]))]
    # w_ab with lower a,b. dw_ab + w_a^c w_cb. curvature of A^i: dA^i + k eps A A, k fixed by consistency below
    F=[]
    for i,(a,b) in enumerate(((2,3),(3,1),(1,2))):
        Om=lambda a,b: add((1,d(w[a][b])),*[(eta[k],wedge(w[a][k],w[k][b])) for k in R])
        F.append(add((1,Om(a,b)),(sp.I,Om(0,i+1))))
        j,k=(i+1)%3,(i+2)%3
        AA=wedge(A[j],A[k]); diff=add((1,F[-1]),(-1,d(A[i])),(1,AA)); assert all(sp.simplify(q)==0 for q in diff.values()),'curvature sign'
    FF=add(*[(1,wedge(f,f)) for f in F]); CS=add(*[(1,wedge(a,d(a))) for a in A],(-2,wedge(A[0],wedge(A[1],A[2]))))
    dCS=add((1,FF),(-1,d(CS))); assert all(sp.simplify(q)==0 for q in dCS.values()),'dCS'
    # null components
    P=add((1,A[1]),(sp.I,A[2])); M=add((1,A[1]),(-sp.I,A[2]))
    CSn=add((1,wedge(A[0],d(A[0]))),(sp.Rational(1,2),wedge(P,d(M))),(sp.Rational(1,2),wedge(M,d(P))),(-sp.I,wedge(A[0],wedge(P,M))))
    assert all(sp.simplify(q)==0 for q in add((1,CS),(-1,CSn)).values()),'null form'
    return sp.simplify(FF.get((0,1,2,3),0)/C.det()),CS
p=[sp.Rational(-1,3),sp.Rational(2,3),sp.Rational(2,3)]
t=sp.symbols('t',positive=True); X=(t,x,y,z); s=sp.symbols('s',positive=True)
C=sp.diag(1,*[t**q for q in p]); C[1,3]=e*y*t**p[0]
FFv,CS=cs(C); FFv=sp.series(sp.expand(FFv),e,0,2).removeO()
print('B F.F/vol on Kasner+e*mode, frame of slices:',sp.simplify(FFv),'  (E^2=8/27 t^-4, 2iE.B with E.B=e*2/3... )')
h=sp.log(1+t); Bst=sp.eye(4); Bst[0,0]=Bst[1,1]=sp.cosh(h).rewrite(sp.exp); Bst[0,1]=Bst[1,0]=sp.sinh(h).rewrite(sp.exp)
FF2,_=cs((Bst*sp.diag(1,*[t**q for q in p])).applyfunc(sp.simplify)); print('B same on Kasner, boosted frame:',sp.simplify(FF2))
# C. variation identity off shell: a_i(t) arbitrary. sqrt(g)GB = d/dt(8 a'b'c')
a1,a2,a3=[sp.Function(f)(t) for f in 'abc']
from kasner import geom,ricci
import kasner as K
def GBdens(C,order=0):
    Rm=geom(C.subs(t,K.t),order); r=ricci(Rm); s_=sum(eta[a]*r[a,a] for a in R)
    return (sum(eta[a]*eta[b]*eta[c_]*eta[f]*Rm(a,b,c_,f)**2 for a in R for b in R for c_ in R for f in R)-4*sum(eta[a]*eta[b]*r[a,b]**2 for a in R for b in R)+s_**2)
q=GBdens(sp.diag(1,a1,a2,a3)).subs(K.t,t)*a1*a2*a3
print("C sqrt(g)*Euler - 8 (a'b'c')' =",sp.simplify(q-sp.diff(8*sp.diff(a1,t)*sp.diff(a2,t)*sp.diff(a3,t),t)))
# D. sigma model at weak coupling
r,T,beta,u=sp.symbols('r T beta u',positive=True) # T=-t>0, u=r/T
Fh=2*sp.atan(r/T); Fr=sp.diff(Fh,r); Ft=-sp.diff(Fh,T)
a=sp.simplify(sp.integrate(sp.simplify((r**2*(Fr**2+Ft**2)+2*sp.sin(Fh)**2).rewrite(sp.tan).trigsimp() if False else sp.simplify(r**2*(Fr**2+Ft**2)+2*4*r**2*T**2/(r**2+T**2)**2)),(r,0,r))/r)
de=sp.simplify(-sp.integrate(sp.simplify(r*(Fr**2+Ft**2)),(r,0,r)))
print('D a=2m/(r beta)=',sp.factor(a),' momentum constraint  -a_t + 2 r Fr Ft=',sp.simplify(sp.diff(a,T)*1+2*r*Fr*Ft),' (0 for one sign:)',sp.simplify(sp.diff(a,T)-2*r*Fr*Ft))
AA=1-beta*a
# GB of -N^2dT^2+dr^2/A+r^2dOmega : K2 etc, exact formulas
N2=AA*sp.exp(-2*beta*de)
g2=sp.diag(-N2,1/AA); Y=(T,r); gi=g2.inv()
G=[[[sum(gi[i,l]*(sp.diff(g2[l,j],Y[k])+sp.diff(g2[l,k],Y[j])-sp.diff(g2[j,k],Y[l])) for l in(0,1))/2 for k in(0,1)] for j in(0,1)] for i in(0,1)]
H=sp.Matrix(2,2,lambda i,j: -G[1][i][j]) # hess r
def tay(f,n): return sp.simplify(sp.diff(f,beta,n).subs(beta,0)/sp.factorial(n))
R0101=(sp.diff(G[0][1][1],T)-sp.diff(G[0][1][0],r)+sum(G[0][0][m]*G[m][1][1]-G[0][1][m]*G[m][1][0] for m in(0,1))) # R^0_{1 0 1}
K2=R0101/g2[1,1]
k2=tay(K2,1); H1=H.applyfunc(lambda f:tay(f,1)); kS=a/r**2
detH=sp.simplify(-(H1[0,0]*H1[1,1]-H1[0,1]**2)) # det of mixed components, flat eta
# GB = 8 (K2*KS + det(H)/r^2) for warped product (curvatures R_{a th b th}= -H_ab r)
GB2=sp.factor(sp.simplify((8*(k2*kS+detH/r**2)).subs(r,u*T)*T**4))
print('D Euler density at order beta^2, times t^4:',GB2,' at u=0:',sp.limit(GB2,u,0))
print('D integral over the slice, 0<u<1, weight 4 pi u^2:',sp.N(sp.Integral(4*sp.pi*u**2*GB2,(u,0,1)).evalf()))
