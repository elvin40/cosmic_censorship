# One-cone storage-function SDP. Normalized variables at outer distance d (rho=a/d):
# U=J/d, b=B/d^2, g=gamma(d); P,e,m,s0,s1 (degree 2, nonneg). Find F0,F1,F2,mu with
# D0+3F0+F0' + rho(D1+2F1+F1') + rho^2(D2+F2+F2') = certified nonnegative.
import itertools,sys,numpy as np,cvxpy as cp
V=['U','b','g','P','e','m','s0','s1','r'];ix={v:i for i,v in enumerate(V)}
def mono(*n):
    z=[0]*9
    for q in n:z[ix[q]]+=1
    return tuple(z)
def mul(p,q):
    o={}
    for a,x in p.items():
        for b,y in q.items():
            k=tuple(map(sum,zip(a,b)));o[k]=o.get(k,0)+x*y
    return o
def add(*ps):
    o={}
    for p in ps:
        for k,x in p.items():o[k]=o.get(k,0)+x
    return o
def sc(c,p):return {k:c*x for k,x in p.items()}
v={q:{mono(q):1.0} for q in V};one={mono():1.0}
U,b,g,P,e,m,s0,s1,r=[v[q] for q in V]
be=add(g,sc(-1,U));g2=mul(g,g)
dot={'U':add(g,sc(-1,U)),'b':add(U,sc(-2,b)),'P':add(mul(be,be),sc(-1,P)),'e':add(sc(-1,g2),sc(-1,e)),'m':add(mul(U,U),sc(-3,m)),'s0':add(g2,sc(-3,s0)),'s1':add(g2,sc(-2,s1))}
def flow(M):   # derivative of a monomial (tuple)
    o={}
    for q,dq in dot.items():
        i=ix[q]
        if M[i]:
            z=list(M);z[i]-=1;o=add(o,sc(M[i],mul({tuple(z):1.0},dq)))
    return o
deg=[1,1,1,2,2,2,2,2,0]
def Fmons(vs):
    out=[]
    for p in itertools.product(range(5),repeat=len(vs)):
        if sum(x*deg[ix[q]] for x,q in zip(p,vs))==4:
            z=[0]*9
            for x,q in zip(p,vs):z[ix[q]]=x
            out.append(tuple(z))
    return out
def build(Fv=('U','b','P','e','m','s0','s1'),mu=None,Zs=('P','e','m','s0','s1'),funcs=(0,1,2),drop=(),obj='kappa',verbose=False,extra=None):
    terms={}  # monomial -> list of cvxpy scalars
    def put(p,var,rp=0,s=1):
        for k,x in p.items():
            kk=k[:8]+(k[8]+rp,);terms.setdefault(kk,[]).append(s*x*var)
    con=[]
    MU=cp.Variable() if mu is None else cp.Constant(mu);con+= [MU<=1.5] if mu is None else []
    D0=add(mul(e,e),sc(-1,mul(e,mul(U,U))),mul(e,m),mul(m,mul(U,U)),sc(-.5,mul(mul(U,U),mul(U,U))),mul(P,s0))
    D1=add(sc(2,mul(P,s1)),sc(-2,mul(P,mul(U,b))));D2=mul(P,P)
    put(D0,cp.Constant(1));put(mul(e,e),MU,0,-1);put(D1,cp.Constant(1),1);put(D2,cp.Constant(1),2)
    F=[]
    Fm=Fmons(Fv)
    for j in range(3):
        f={}
        for M in Fm:
            if j==0 and M==mono('P','P'):continue
            if j==2 and M==mono('e','e'):continue
            if (j,M) in drop: continue
            f[M]=cp.Variable();put(add(sc(3-j,{M:1.0}),flow(M)),f[M],j)
        F.append(f)
    get=lambda j,*n:F[j].get(mono(*n),cp.Constant(0))
    con.append(get(0,'P','U','U')+get(0,'P','U','b')+get(0,'P','b','b')+get(0,'P','m')<=0)
    kap=-get(0,'P','s1');con.append(kap>=0)
    con.append(MU+get(1,'e','e')-get(1,'P','P')>=0)
    con.append(get(2,'e','U','U')+get(2,'e','U','b')/2+get(2,'e','b','b')/4+get(2,'e','m')/3+get(2,'e','s0')/3+get(2,'e','s1')/2>=0)
    # moment matrix of (s gamma, gamma, J, 1)
    UU=mul(U,U);h=lambda c,p:sc(c,p)
    T=[[s0,s1,add(h(.5,UU),h(-.5,m)),add(U,h(-1,b))],[s1,add(P,UU),h(.5,UU),U],[add(h(.5,UU),h(-.5,m)),h(.5,UU),m,b],[add(U,h(-1,b)),U,b,one]]
    lin=[U,b,g];w=[P,e,m,s0,s1,UU,mul(U,b),mul(b,b),mul(g,U),mul(g,b)]
    B4=[(f,l) for f in funcs for l in lin]+[(3,q) for q in w];B2=[(f,one) for f in funcs]+[(3,l) for l in lin]
    PS=[]
    def gram(basis,mult,name):
        n=len(basis)
        ent=[[mul(mult,mul(T[x[0]][y[0]],mul(x[1],y[1]))) for y in basis] for x in basis]
        X=cp.Variable((2*n,2*n),PSD=True);Y=cp.Variable((n,n),PSD=True);PS.append((name,basis,X,Y))
        for i in range(n):
            for j in range(n):
                put(ent[i][j],-X[i,j]);put(ent[i][j],-X[i,j+n]-X[i+n,j],1);put(ent[i][j],-X[i+n,j+n],2);put(ent[i][j],-Y[i,j],1)
    gram(B4,one,'1')
    for z in Zs: gram(B2,v[z],z)
    L=[]
    for x,y in itertools.combinations_with_replacement(Zs,2):
        for j in range(3):
            c=cp.Variable(nonneg=True);L.append((x,y,j,c));put(mul(v[x],v[y]),-c,j)
    for k,l in terms.items():con.append(cp.sum(cp.hstack(l))==0 if len(l)>1 else l[0]==0)
    if extra: con+=extra(get,MU)
    return con,kap,MU,F,PS,L,get
name=lambda M:''.join(q+('^%d'%x if x>1 else '')+' ' for q,x in zip(V,M) if x).strip()
if __name__=='__main__':
    con,kap,MU,F,PS,L,get=build()
    pr=cp.Problem(cp.Maximize(kap),con);pr.solve(solver=cp.CLARABEL)
    print(pr.status,'kappa',kap.value,'mu',MU.value)
    for j,f in enumerate(F):print('F',j,{name(M):round(float(x.value),3) for M,x in f.items() if abs(x.value)>1e-3})
