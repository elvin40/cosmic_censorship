"""Exact certificate: for all polynomials h of degree d (modulo constants), at arrival V=1: N1=2c1c3-c2^2>0, optionally N2=6c1^2c4-c2^3>0, N3=3c2c4-2c3^2>0.
c_n are forms of degree 2n in the d coefficients (exact interpolation + exact check at extra points). Positivity on each face of the cube by Bernstein coefficients in integer arithmetic, with bisection."""
from w6 import *;import itertools,time,numpy as np
from arrmin import basis,f
d,which=int(sys.argv[1]),int(sys.argv[2]);t0=time.time();nmax=4 if which>1 else 3
# rational basis nearly orthonormal for c1
B=[ (Y+X)**k for k in range(1,d+1)];q=lambda p:ev(coeffs(p,1),1,1)[0];G=np.array([[f((q(a+b)-q(a)-q(b))/2) for b in B] for a in B]);L=np.linalg.inv(np.linalg.cholesky(G)).T
S=[[fmpq(int(round(L[i,j]*64)),64) for j in range(d)] for i in range(d)];E=[sum((S[i][j]*B[i] for i in range(d)),Z) for j in range(d)]
expo=lambda n:[e for e in itertools.product(range(n+1),repeat=d) if sum(e)==n]
import random;R=random.Random(5)
def val(p,n): return ev(coeffs(sum((fmpq(a)*b for a,b in zip(p,E)),Z),n),1,1)
ex=[expo(2*n) for n in range(1,nmax+1)];m=len(ex[-1]);pts=[];seen=set()
while len(pts)<m+6:
    p=tuple(R.randint(-9,9) for _ in range(d))
    if not any(p): continue
    g_=np.gcd.reduce([abs(a) for a in p]);p=tuple(int(a//g_) for a in p);p=p if next(a for a in p if a)>0 else tuple(-a for a in p)
    if p not in seen: seen.add(p);pts.append(p)
vals=[val(p,nmax) for p in pts];form=[]
mon=lambda p,e:fmpq(np.prod([int(a)**int(b) for a,b in zip(p,e)],dtype=object)) 
for n in range(nmax):
    k=len(ex[n]);r=0;use=pts[:k]
    A=fmpq_mat(k,k,[mon(p,e) for p in use for e in ex[n]])
    s=A.solve(fmpq_mat(k,1,[v[n] for v in vals[:k]]));F={e:s[i,0] for i,e in enumerate(ex[n])}
    assert all(sum((F[e]*mon(p,e) for e in ex[n]),fmpq(0))==v[n] for p,v in zip(pts[k:],vals[k:]));form.append(F)
mul=lambda A,B_:(lambda o:[o.__setitem__(k:=tuple(a+b for a,b in zip(e,g)),o.get(k,fmpq(0))+u*w) for e,u in A.items() for g,w in B_.items()] and o)({})
def add(A,B_,c): o=dict(A);[o.__setitem__(k,o.get(k,fmpq(0))+c*w) for k,w in B_.items()];return o
sc=lambda A,c:{k:c*w for k,w in A.items()};c=form
N=[None,add(sc(mul(c[0],c[2]),2),mul(c[1],c[1]),-1)]
if nmax>3: N+=[add(sc(mul(mul(c[0],c[0]),c[3]),6),mul(mul(c[1],c[1]),c[1]),-1),add(sc(mul(c[1],c[3]),3),mul(c[2],c[2]),-2)]
from math import comb,lcm
def certify(P):
    D=sum(next(iter(P)));boxes=0;big=0
    for face in range(d):             # x_face=1 (P even), others in [-1,1]
        T=np.full((D+1,)*(d-1),fmpq(0),object)
        for e,w in P.items(): i=tuple(x for j,x in enumerate(e) if j!=face);T[i]+=w
        # x=2t-1, power basis in t, then Bernstein
        M1=[[sum(0 for _ in ()) or (fmpq(comb(a,b)*2**b*(-1)**(a-b)) if b<=a else fmpq(0)) for a in range(D+1)] for b in range(D+1)]
        M2=[[fmpq(comb(j,b),comb(D,b)) if b<=j else fmpq(0) for b in range(D+1)] for j in range(D+1)]
        MM=np.array([[sum((M2[j][b]*M1[b][a] for b in range(D+1)),fmpq(0)) for a in range(D+1)] for j in range(D+1)],object)
        for ax in range(d-1): T=np.moveaxis(np.tensordot(MM,T,axes=(1,ax)),0,ax)
        l=1
        for w in T.flat: l=lcm(l,int(w.q))
        T=np.array([int(w.p)*(l//int(w.q)) for w in T.flat],object).reshape(T.shape)
        st=[(T,0)]
        while st:
            T,dep=st.pop();boxes+=1;big=max(big,dep)
            if min(T.flat)>0: continue
            cor=[T[i] for i in itertools.product((0,-1),repeat=d-1)]
            if min(cor)<=0: return False,boxes,big
            if boxes>200000: return None,boxes,big
            ax=dep%(d-1);A=np.moveaxis(T,ax,0).copy();Lf=[A[0]*2**D];U=A
            Rg=[A[-1]*2**D]
            for r in range(1,D+1): U=U[:-1]+U[1:];Lf.append(U[0]*2**(D-r));Rg.append(U[-1]*2**(D-r))
            st+= [(np.moveaxis(np.array(Lf,object),0,ax),dep+1),(np.moveaxis(np.array(Rg[::-1],object),0,ax),dep+1)]
    return True,boxes,big
if d==1: print('d=1',{k:str(v) for k,v in (N[1]).items()})
else:
    for i in range(1,len(N)):
        print('degree',d,('','2c1c3-c2^2','6c1^2c4-c2^3','3c2c4-2c3^2')[i],'positive for all coefficients (certified):',*certify(N[i]),'(boxes, depth) %.0fs'%(time.time()-t0),flush=True)
