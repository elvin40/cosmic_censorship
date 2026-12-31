"""Storage-function SDP, g eliminated: I0 = int g P' KK ds. Seek Y=r(y0+r y1+r^2 y2)/(1+r), r=1/s, quartic y_l, with
 P'(KK-c*kappa) + Y' + (1+1/s)P'Y >= 0 whenever kappa<=k0.   Then I0 >= c kappa Q.
Scaled state at s: g=s*gamma, J, b=BB/s, e=s*e, m=N/s, t=S1, q=S2/s, n=int_s tau gamma^2, R=s^2 int_s beta^2/d, w=s int_s (BB/d^2)^2."""
import numpy as np,scipy.sparse as sp,cvxpy as cp,sys,itertools,time,json
from collections import defaultdict
VN='gJbemtqnRw';NV=len(VN);DEG=[1,1,1]+[2]*7
mono=lambda s:tuple(s.count(c) for c in VN)
def mul(*ps):
    r={(0,)*NV:1.}
    for p in ps:
        q=defaultdict(float)
        for a,x in r.items():
            for b_,y in p.items(): q[tuple(map(sum,zip(a,b_)))]+=x*y
        r=q
    return {k:v for k,v in r.items() if abs(v)>1e-15}
def add(*ps):
    q=defaultdict(float)
    for p in ps:
        for a,x in p.items(): q[a]+=x
    return {k:v for k,v in q.items() if abs(v)>1e-15}
sc=lambda c,p:{k:c*v for k,v in p.items()}
P=lambda **k:{mono(a):float(c) for a,c in k.items()}
g,J,b,e,m,t,q,n,R,w=[{mono(c):1.} for c in VN];one={(0,)*NV:1.}
be2=P(gg=1,gJ=-2,JJ=1);kap=P(t=1,n=1)
dot=dict(zip(VN,[None,g,P(J=1,b=-1),P(e=1,gg=-1),P(JJ=1,m=-1),P(gg=1),P(gg=1,q=-1),P(gg=-1),P(R=2,gg=-1,gJ=2,JJ=-1),P(w=1,bb=-1)]))
def flow(p):
    out=[]
    for a,x in p.items():
        assert a[0]==0
        for i in range(1,NV):
            if a[i]: l=list(a);l[i]-=1;out.append(mul({tuple(l):x*a[i]},dot[VN[i]]))
    return add(*out) if out else {}
KK=[P(JJ=1,m=-1,q=1,n=2),P(e=5,JJ=3,t=2,bb=1,w=-3),P(R=2)]
def wgen(a):   # a*e - w + V(J,b) >= 0, V minimal at (J,b)=(1,1),(1,.5)
    x=cp.Variable(3);al,bt,gm=x;M=cp.bmat([[a,-al,-bt/2],[-al,al-bt,bt-gm+bt/2-bt/2],[-bt/2,bt-gm,3*gm-1]])
    # form: a g^2 - b^2 - (Vdot - V)
    Vd=None
    pr=cp.Problem(cp.Minimize(2*al+1.5*bt+1.25*gm),[M>>1e-6*np.eye(3)]);pr.solve();return x.value
def gens(As=(1.8,3.)):
    H=[e,add(n,sc(-1,e)),R,P(e=1,JJ=1,R=-1),P(t=1,q=-1),P(t=1,JJ=-2,Jb=4,bb=-2),w,P(q=4,JJ=2,m=-1),P(q=7.2,JJ=1.2,m=-1)]  # last two: Hardy, a^2/(a-1) q + a J^2 - m >= 0
    for a in As: al,bt,gm=wgen(a);H.append(P(e=a,w=-1,JJ=al,Jb=bt,bb=gm))
    return H
G1=[[one,P(J=1,b=-1),b],[P(J=1,b=-1),q,P(JJ=.5,m=-.5)],[b,P(JJ=.5,m=-.5),m]]   # (1, tau gamma, J) on (0,1)
Z=[g,J,b]
E1=[('z',i) for i in range(3)]+[('f',1),('f',2)]
def ip1(x,y):
    if x[0]=='z' and y[0]=='z': return mul(Z[x[1]],Z[y[1]])
    if x[0]=='z': return mul(Z[x[1]],G1[0][y[1]])
    if y[0]=='z': return mul(Z[y[1]],G1[0][x[1]])
    return G1[x[1]][y[1]]
K1=[[ip1(x,y) for y in E1] for x in E1]
E2=[((j,k),0,0) for j in range(3) for k in range(j,3)]+[((j,),i,0) for j in range(3) for i in (1,2)]+[((),i,k) for i in (1,2) for k in (1,2)]
K2=[[mul(*[Z[j] for j in x[0]+y[0]],G1[x[1]][y[1]],G1[x[2]][y[2]]) for y in E2] for x in E2]
SQ=[mul({mono(a):1.},one) for a in ('gg','gJ','gb','JJ','Jb','bb','e','n','t','m','q','R','w')]
K3=[[mul(x,y) for y in SQ] for x in SQ]
class Lin:
    def __init__(s): s.rows=defaultdict(list);s.const=defaultdict(float)
    def c(s,p,l,k=1.):
        for a,x in p.items(): s.const[(a,l)]+=k*x
    def v(s,p,l,var,i,k=1.):
        for a,x in p.items(): s.rows[(a,l)].append((var,i,k*x))
    def close(s):
        keys=sorted(set(s.rows)|set(s.const));A={};ex=np.array([s.const.get(k,0.) for k in keys])
        for r,k in enumerate(keys):
            for var,i,x in s.rows.get(k,[]): A.setdefault(var.id,(var,[],[],[]));z=A[var.id];z[1].append(r);z[2].append(i);z[3].append(x)
        for var,r,c,x in A.values(): ex=ex+sp.csr_matrix((x,(r,c)),shape=(len(keys),var.size))@cp.vec(var,order='F')
        return ex==0
class Cert:
    def __init__(s,H): s.H=H;s.cons=[];s.log=[]
    def psd(s,L,K,lev,mult=one,k=-1.,tag=''):
        nK=len(K);Q=len(lev);X=cp.Variable((nK*Q,nK*Q),PSD=True) if nK*Q>1 else cp.Variable((1,1),nonneg=True)
        for i in range(nK):
            for j in range(nK):
                p=mul(mult,K[i][j])
                for a in range(Q):
                    for c in range(Q): L.v(p,(lev[a]+lev[c])//2,X,(a*nK+i)+(c*nK+j)*nK*Q,k)
        s.log.append((tag,lev,X));return X
    def S4(s,L,l0,l1,cH=None):
        "subtract an S4 element with levels l0..l1"
        pairs=[(2*l,2*l+2) for l in range(l0,l1)] or [(2*l0,)]
        for lv in pairs: s.psd(L,K2,lv,tag='K2')
        for lv in pairs: s.psd(L,K3,lv,tag='K3')
        if l1>l0: s.psd(L,K2,(2*l0+1-1+0,),tag='K2')
        for ih,h in enumerate(s.H):
            for lv in pairs: s.psd(L,K1,lv,h,tag='K1*H%d'%ih)
        # half-integer levels: basis with odd powers
        if l1>l0:
            for l in range(l0,l1):
                pass
        for i in range(len(s.H)):
            for j in range(i,len(s.H)):
                for l in range(l0,l1+1): s.psd(L,[[one]],(2*l,),mul(s.H[i],s.H[j]),tag='H%dH%d'%(i,j))
    def S2(s,name=''):
        "returns list of (poly,var,idx): generic S2 element (nonnegative quadratic)"
        out=[]
        X=cp.Variable((5,5),PSD=True);s.log.append((name+'K1',None,X))
        for i in range(5):
            for j in range(5): out.append((K1[i][j],X,i+5*j))
        for ih,h in enumerate(s.H): v=cp.Variable((1,1),nonneg=True);s.log.append((name+'H%d'%ih,None,v));out.append((h,v,0))
        return out
quart=[a for a in itertools.product(*[range(1)],*[range(5)]*2,*[range(3)]*7) if sum(x*y for x,y in zip(a,DEG))==4]
sm={'J':1,'b':1,'e':1,'m':2,'t':2,'q':2,'n':0,'R':2,'w':1}   # order at s->0
def allowed(l,a):
    o=sum(sm[c]*a[VN.index(c)] for c in VN[1:])
    return o>l      # drop anything with nonzero or infinite limit at s=0 (Y ~ r^l y_l near s=0)
def build(k0,cfix=None,nt=2,boundary0=True):
    C=Cert(gens());L=Lin();c=cp.Variable((1,1)) if cfix is None else None
    pw=[1,2,1]
    for i,x in enumerate(pw):
        for l in range(3): L.c(mul(be2,KK[l]),l+i,x)
        if c is not None: L.v(mul(be2,kap),i,c,0,-x)
        else: L.c(mul(be2,kap),i,-x*cfix)
    ys=[];lows=[]
    for l in range(3):
        M=[a for a in quart if allowed(l,a) or (boundary0 and l==0 and a in(mono('ne'),mono('nw')))or(boundary0 and l==1 and a in(mono('ee'),mono('ew'),mono('ww'),mono('nR')))]
        y=cp.Variable((len(M),1));ys.append((M,y))
        for i,a in enumerate(M):
            f=flow({a:1.});L.v(add(f,{a:-(l+1.)}),l,y,i);
            f2=add(f,{a:-float(l)})
            if f2: L.v(f2,l+1,y,i)
            if not allowed(l,a): C.cons.append(y[i,0]>=0)
        LL=Lin()
        for i,a in enumerate(M): LL.v({a:1.},0,y,i)
        if l<nt:
            for p,v,i in C.S2('tau%d '%l):
                LL.v(mul(kap,p),0,v,i)
                for ii,x in enumerate(pw): L.v(mul(be2,p),l+1+ii,v,i,-x*k0)
        C.S4(LL,0,0);C.cons.append(LL.close())
    C.S4(L,0,4);C.cons.append(L.close())
    return C,c,ys
if __name__=='__main__':
    for k0 in map(float,sys.argv[1].split(',')):
        t0=time.time();C,c,ys=build(k0);pr=cp.Problem(cp.Maximize(c[0,0]),C.cons+[c<=3]);print('built %.0f'%(time.time()-t0),flush=True)
        pr.solve(solver=cp.CLARABEL,max_iter=100);print('k0',k0,pr.status,'c',c.value,'%.0fs'%(time.time()-t0),flush=True)
