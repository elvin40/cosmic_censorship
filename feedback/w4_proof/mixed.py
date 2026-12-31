# Mixed version (two independent fields): cross part (bidegree 2,2) of the vector identity. Same storage-function SDP.
import itertools,sys,numpy as np,cvxpy as cp
from sdp1 import dot as DOT,V as V1,mul,add,sc,Fmons
N=8   # variables per field; monomials: 16 exponents + rho
def emb(p,k):  # embed one-field polynomial into field k
    o={}
    for M,x in p.items():
        z=[0]*17
        for i in range(8):z[8*k+i]=M[i]
        z[16]=M[8];o[tuple(z)]=x
    return o
ix={v:i for i,v in enumerate(V1)}
def var(q,k):
    z=[0]*17;z[8*k+ix[q]]=1;return {tuple(z):1.0}
one={tuple([0]*17):1.0}
f={q:var(q,0) for q in V1[:8]};h={q:var(q,1) for q in V1[:8]}
D={}
for k in (0,1):
    for q,p in DOT.items():D[8*k+ix[q]]=emb(p,k)
def flow(M):
    o={}
    for i,dq in D.items():
        if M[i]:
            z=list(M);z[i]-=1;o=add(o,sc(M[i],mul({tuple(z):1.0},dq)))
    return o
cr=lambda X,Y:add(mul(X(f),Y(h)),mul(X(h),Y(f)))   # cross part of X*Y, X,Y quadratic one-field quantities
q_=lambda s:(lambda F:F[s]);uu=lambda F:mul(F['U'],F['U']);ub=lambda F:mul(F['U'],F['b']);bb=lambda F:mul(F['b'],F['b'])
D0=lambda:add(cr(q_('e'),q_('e')),sc(-1,cr(q_('e'),uu)),cr(q_('e'),q_('m')),cr(q_('m'),uu),sc(-.5,cr(uu,uu)),cr(q_('P'),q_('s0')))
D1=add(sc(2,cr(q_('P'),q_('s1'))),sc(-2,cr(q_('P'),ub)));D2=cr(q_('P'),q_('P'))
quads={'P':q_('P'),'e':q_('e'),'m':q_('m'),'s0':q_('s0'),'s1':q_('s1'),'UU':uu,'Ub':ub,'bb':bb}
def T6(F):  # Gram matrix of (s gamma, gamma, J, U, b, g), last three constants
    U,b,g=F['U'],F['b'],F['g'];UU=mul(U,U)
    a=[F['s0'],F['s1'],add(sc(.5,UU),sc(-.5,F['m'])),F['P'],F['m']]
    mean=[add(U,sc(-1,b)),U,b];T=[[None]*6 for _ in range(6)]
    T[0][0],T[0][1],T[0][2],T[1][1],T[1][2],T[2][2]=a[0],a[1],a[2],add(a[3],UU),sc(.5,UU),a[4]
    L=[U,b,g]
    for i in range(3):
        for j in range(3):T[i][3+j]=mul(mean[i],L[j]);T[3+i][3+j]=mul(L[i],L[j])
    for i in range(6):
        for j in range(i):T[i][j]=T[j][i]
    return T
def build(mu=None,funcs=True,Fdrop=()):
    terms={}
    def put(p,v,rp=0,s=1):
        for k,x in p.items():terms.setdefault(k[:16]+(k[16]+rp,),[]).append(s*x*v)
    con=[];MU=cp.Variable() if mu is None else cp.Constant(mu);C=cp.Constant(1)
    if mu is None:con.append(MU<=1.5)
    put(D0(),C);put(cr(q_('e'),q_('e')),MU,0,-1);put(D1,C,1);put(D2,C,2)
    F={}
    for j in range(3):
        for x,y in itertools.combinations_with_replacement(quads,2):
            if (j,x,y)in((0,'P','P'),(2,'e','e')) or (j,x,y) in Fdrop:continue
            p=cr(quads[x],quads[y]);w=cp.Variable();F[j,x,y]=w
            put(sc(3-j,p),w,j)
            for M,c in p.items():put(sc(c,flow(M)),w,j)
    G=lambda j,x,y:F.get((j,x,y),F.get((j,y,x),cp.Constant(0)))
    con.append(G(0,'P','UU')+G(0,'P','Ub')+G(0,'P','bb')+G(0,'P','m')<=0);kap=-G(0,'P','s1');con.append(kap>=0)
    con.append(MU+G(1,'e','e')-G(1,'P','P')>=0)
    con.append(G(2,'e','UU')+G(2,'e','Ub')/2+G(2,'e','bb')/4+G(2,'e','m')/3+G(2,'e','s0')/3+G(2,'e','s1')/2>=0)
    Tf,Th=T6(f),T6(h);R=range(6) if funcs else range(3,6)
    def gram(ent):
        n=len(ent);X=cp.Variable((2*n,2*n),PSD=True);Y=cp.Variable((n,n),PSD=True)
        for i in range(n):
            for j in range(n):
                put(ent[i][j],-X[i,j]);put(ent[i][j],-X[i,j+n]-X[i+n,j],1);put(ent[i][j],-X[i+n,j+n],2);put(ent[i][j],-Y[i,j],1)
    B=[(i,j) for i in R for j in R];gram([[mul(Tf[a[0]][c[0]],Th[a[1]][c[1]]) for c in B] for a in B])
    Z=['P','e','m','s0','s1']
    for z in Z:
        gram([[mul(f[z],Th[i][j]) for j in R] for i in R]);gram([[mul(h[z],Tf[i][j]) for j in R] for i in R])
        for y in Z:
            for j in range(3):put(mul(f[z],h[y]),-cp.Variable(nonneg=True),j)
    for k,l in terms.items():con.append(cp.sum(cp.hstack(l))==0 if len(l)>1 else l[0]==0)
    return con,kap,MU,F
if __name__=='__main__':
    import time
    for fn in (False,True):
        t=time.time();con,kap,MU,F=build(funcs=fn);pr=cp.Problem(cp.Maximize(kap),con)
        try:pr.solve(solver=cp.CLARABEL)
        except Exception as x:print(fn,'fail',x)
        print('funcs',fn,pr.status,kap.value,MU.value,'viol',max(np.abs(c.violation()).max() for c in con) if kap.value is not None else '',time.time()-t,flush=True)
        if kap.value is not None:print({k:round(float(v.value),3) for k,v in F.items() if abs(v.value)>1e-3})
