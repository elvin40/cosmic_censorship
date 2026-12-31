"""Semidefinite search: storage function V=g*r*(v0+r v1+r^2 v2) that proves I0 >= c*K2*Qinf for K2<=ks (one cone, a=1, r=1/d).
Variables (dimensionless): g=d*gamma, U=J, b=B/d, P=d*P, Q=d*Q/gfac, e=d*e, m=N/d, s=S2/d, t=S1, n=int_d^inf t gamma^2."""
import numpy as np,scipy.sparse as sp,cvxpy as cp,sys,itertools
from collections import defaultdict
VN='gUbPQemstn';NV=len(VN);DEG=[1,1,1]+[2]*7
def mono(s): return tuple(s.count(c) for c in VN)
def poly(**k): return {mono(a):float(c) for a,c in k.items()}
def mul(*ps):
    r={(0,)*NV:1.}
    for p in ps:
        q=defaultdict(float)
        for a,x in r.items():
            for b,y in p.items(): q[tuple(i+j for i,j in zip(a,b))]+=x*y
        r={k:v for k,v in q.items() if v}
    return r
def add(*ps):
    q=defaultdict(float)
    for p in ps:
        for a,x in p.items(): q[a]+=x
    return {k:v for k,v in q.items() if abs(v)>1e-15}
def sc(c,p): return {k:c*v for k,v in p.items()}
g,U,b,P,Q,e,m,s,t,n=[{mono(c):1.} for c in VN]
one={(0,)*NV:1.};UU=mul(U,U);be2=add(mul(g,g),sc(-2,mul(g,U)),UU);W=add(P,sc(-1,Q))
FL=[g and None,g,add(U,sc(-1,b)),add(be2,P),add(be2,Q),add(sc(-1,mul(g,g)),e),add(UU,sc(-1,m)),add(mul(g,g),sc(-1,s)),mul(g,g),sc(-1,mul(g,g))]
def flow(p):
    out=[]
    for a,x in p.items():
        assert a[0]==0
        for i in range(1,NV):
            if a[i]:
                l=list(a);l[i]-=1;out.append(mul({tuple(l):x*a[i]},FL[i]))
    return add(*out)
# Gram matrix in L2(0,1) of f=(gamma,1,t*gamma,J)
Umb=add(U,sc(-1,b));h=sc(.5,add(UU,sc(-1,m)));G=[[add(P,UU),U,t,sc(.5,UU)],[U,one,Umb,b],[t,Umb,s,h],[sc(.5,UU),b,h,m]]
Z=[g,U,b]
# degree-1 elements: z_j and gamma,t*gamma,J (as functions): inner products
E1=[('z',j) for j in range(3)]+[('f',i) for i in (0,2,3)]
def ip1(x,y):
    if x[0]=='z' and y[0]=='z': return mul(Z[x[1]],Z[y[1]])
    if x[0]=='z': return mul(Z[x[1]],G[1][y[1]])
    if y[0]=='z': return mul(Z[y[1]],G[1][x[1]])
    return G[x[1]][y[1]]
K1=[[ip1(x,y) for y in E1] for x in E1]
# degree-2 elements: (scalar z-monomial, f_i, f_k)
E2=[((j,k),1,1) for j in range(3) for k in range(j,3)]+[((j,),i,1) for j in range(3) for i in (0,2,3)]+[((),i,k) for i in (0,2,3) for k in (0,2,3)]
def ip2(x,y): return mul(*[Z[j] for j in x[0]+y[0]],G[x[1]][y[1]],G[x[2]][y[2]])
K2m=[[ip2(x,y) for y in E2] for x in E2]
class Prob:
    def __init__(s): s.eqs=[];s.cons=[];s.vars=[]
class Lin:  # polynomial in monomials x r-level, coefficients affine in cvxpy variables
    def __init__(s): s.rows=defaultdict(list);s.const=defaultdict(float)
    def c(s,p,l,k=1.):
        for a,x in p.items(): s.const[(a,l)]+=k*x
    def v(s,p,l,var,idx,k=1.):
        for a,x in p.items(): s.rows[(a,l)].append((var,idx,k*x))
    def close(s,P): # ==0
        keys=sorted(set(s.rows)|set(s.const));A={};bb=np.array([s.const.get(k,0.) for k in keys])
        for r,k in enumerate(keys):
            for var,idx,x in s.rows.get(k,[]): A.setdefault(var.id,(var,[],[],[]));q=A[var.id];q[1].append(r);q[2].append(idx);q[3].append(x)
        ex=bb
        for var,r,c,x in A.values(): ex=ex+sp.csr_matrix((x,(r,c)),shape=(len(keys),var.size))@cp.vec(var,order='F')
        P.cons.append(ex==0);return keys
def psd(P,L,K,levels,scal=one,k=1.):
    "adds sum over block matrix with levels: levels=(l0,l1,..): basis (r^i v), base power given by levels[0], couples"
    nK=len(K);q=len(levels);X=cp.Variable((nK*q,nK*q),PSD=True) if nK*q>1 else cp.Variable((1,1),nonneg=True);P.vars.append(X);KK=[[mul(scal,y) for y in r] for r in K]
    for a in range(q):
        for c in range(q):
            l=levels[a]+levels[c];assert l%2==0;l//=2
            for i in range(nK):
                for j in range(nK): L.v(KK[i][j],l,X,(a*nK+i)+(c*nK+j)*nK*q,k)
    return X
SC2=[Q,W,e,add(n,sc(-1,e))]
AUX=[add(P,UU,sc(-1,t)),add(t,sc(-1,s))]
def coneS2(P,L,l,mulp=one,k=1.,):
    psd(P,L,K1,(2*l,),mulp,k)
    for x in SC2+AUX:
        v=cp.Variable((1,1),nonneg=True);P.vars.append(v);L.v(mul(x,mulp),l,v,0,k)
def coneS4(P,L,L0,L1,k=1.,couple=True):
    for l in range(L0,L1+1): psd(P,L,K2m,(2*l,),one,k)
    for x in SC2:
        if couple and L1>L0:
            for l in range(L0,L1): psd(P,L,K1,(2*l,2*l+2),x,k)
        else:
            for l in range(L0,L1+1): psd(P,L,K1,(2*l,),x,k)
    for x in AUX:
        for l in range(L0,L1+1): psd(P,L,K1,(2*l,),x,k)
    S=SC2+[m,s]+AUX
    for i in range(len(S)):
        for j in range(i,len(S)):
            for l in range(L0,L1+1):
                v=cp.Variable((1,1),nonneg=True);P.vars.append(v);L.v(mul(S[i],S[j]),l,v,0,k)
def vmonos(lev):
    out=[]
    for a in itertools.product(range(5),range(5),*[range(3)]*7):
        a=(0,)+a
        if sum(x*y for x,y in zip(a,DEG))!=4: continue
        g_,U_,b_,P_,Q_,e_,m_,s_,t_,n_=a
        if Q_==2 or n_==2: continue
        if lev==0 and P_+Q_==2: continue
        if lev==1 and e_ and n_: continue
        if lev==2 and (e_==2 or (n_ and not P_ and not Q_)): continue
        out.append(a)
    return out
def build(cc,ks,sext=True,levels=3):
    P_=Prob();L=Lin();r=1
    L.c(add(mul(Q,be2),mul(Q,s),sc(-1,mul(Q,m))),0);kap=add(t,n)
    c=cp.Variable((1,1)) if cc is None else None
    if c is None: L.c(mul(kap,be2),0,-cc)
    else: L.v(mul(kap,be2),0,c,0,-1.)
    L.c(add(mul(add(e,UU),be2),sc(2,mul(Q,be2)),sc(2,mul(Q,t)),sc(-2,mul(Q,U,b))),1);L.c(sc(2,mul(Q,be2)),2)
    V=[];L6=Lin();cons=P_.cons
    for lev in range(3):
        M=vmonos(lev);v=cp.Variable((len(M),1));V.append((M,v));P_.vars.append(v)
        for i,a in enumerate(M):
            p={a:1.};L.v(add(flow(p),sc(-(lev+1.),p)),lev,v,i)
            if a[4]==0: L6.v(p,lev,v,i)
    # boundary at d=infinity: V<=0.  at 0: V>=0
    M,v=V[0];ix=lambda f:[i for i,a in enumerate(M) if f(a)]
    def S(f): 
        I=[i for i,a in enumerate(M) if f(a)];return cp.sum(v[I]) if I else 0
    J2=lambda a:a[1]+a[2]+2*a[6]==2;X=lambda pq,f:S(lambda a:a[3]==pq[0] and a[4]==pq[1] and f(a))
    for f in (J2,lambda a:a[8]==1): cons+= [X((1,0),f)<=0,X((1,0),f)+X((0,1),f)<=0]
    cons.append(S(lambda a:a[5]==1 and a[9]==1)>=0)
    # level1: P^2,PQ -> E^2,Eq (0<=q<=E); at 0: e^2 and e? *; n*(gamma0^2 form) >=0
    M,v=V[1];co=lambda a:v[M.index(mono(a)),0];cons+=[co('PP')<=0,co('PP')+co('PQ')<=0,co('ee')>=0]
    val0=lambda a:.5**a[2]*(1/3)**(a[6]+a[7])*.5**a[8]
    I=[i for i,a in enumerate(M) if a[9]==1 and a[3]==a[4]==0];cons.append(cp.sum(cp.multiply(v[I,0],[val0(M[i]) for i in I]))>=0)
    M,v=V[2];I=[i for i,a in enumerate(M) if a[5]==1 and a[3]==a[4]==0];cons.append(cp.sum(cp.multiply(v[I,0],[val0(M[i]) for i in I]))>=0)
    if sext:
        # tau_i in S2: D4 - ks*be2*(r+r^2)*tau = S4 ; vnq+kap*tau = S4'
        for lev in range(3):
            X1=psd(P_,L,K1,(2*(lev+1),),mul(be2,one),-ks)
            q=len(K1)
            for i in range(q):
                for j in range(q):
                    L.v(mul(be2,K1[i][j]),lev+2,X1,i+j*q,-ks);L6.v(mul(kap,K1[i][j]),lev,X1,i+j*q)
            for x in SC2+AUX:
                w=cp.Variable((1,1),nonneg=True);P_.vars.append(w);L.v(mul(be2,x),lev+1,w,0,-ks);L.v(mul(be2,x),lev+2,w,0,-ks);L6.v(mul(kap,x),lev,w,0)
        coneS4(P_,L6,0,2,-1.);L6.close(P_);top=4
    else: top=2
    coneS4(P_,L,0,top,-1.);L.close(P_);return P_,c,V
if __name__=='__main__':
    import time
    sext=sys.argv[1]=='6';ks=float(sys.argv[2]);t0=time.time();P_,c,V=build(None,ks,sext);print('built',time.time()-t0,flush=True)
    pr=cp.Problem(cp.Maximize(c[0,0]),P_.cons+[c<=3])
    pr.solve(solver=cp.CLARABEL,verbose=False);print('ks',ks,'sextic',sext,pr.status,'c',c.value,'time %.0f'%(time.time()-t0))
