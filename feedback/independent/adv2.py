"""Adversarial search over the base (1 field, 4 pulses, amplitude fraction) for the smallest response of I (variation of K at fixed radius; K-response >= 0 follows from I >= 0)
to ANY conserved added stress with T_uv=0 and the dominant energy condition. rho = min I_H(stress)/I_0-weight(stress); objective: min rho over labels with .1<K<2.5. usage: adv2.py grid seed evals"""
import sys;sys.path.append('../order2')
from adv import *
import red,cvxpy as cp,scipy.sparse as sp
from socp import background
@nb.njit(cache=True,error_model='numpy')
def W(v,h,li,lj,ray,ky):
    """weights of delta K(label) = I + (a nu/r) int (lam/nu) I dw; ray[m]=lam/nu * quadrature weight on the cone li[m], ky[m]=a nu/r"""
    N=len(v);M=len(li);w=np.zeros((M,N,N));e=np.zeros((N,N));z=np.zeros(N);Kl=np.zeros(M)
    for i in range(N-1):
        for j in range(i+1,N):
            e[i,j]=1.;q=red.run(v,h,z,e,True);e[i,j]=0.
            for m in range(M): w[m,i,j]=q[4][li[m],lj[m]]+ky[m]*(ray[m]*q[4][li[m]]).sum();Kl[m]=q[3][li[m],lj[m]]
    return w,Kl
def WK(v,h,li,lj):
    _,L,NU,R=background(v,h[None]);N=len(v);ray=np.zeros((len(li),N));ky=np.zeros(len(li))
    for m,(i,j) in enumerate(zip(li,lj)):
        if j>i:
            q=np.zeros(N);d=np.diff(v[i:j+1]);q[i:j]+=d/2;q[i+1:j+1]+=d/2;ray[m,i:j+1]=q[i:j+1]*L[i,i:j+1]/NU[i,i:j+1];t=np.zeros((5,N));H=evolve(v,h,i);geo(v,H[0][None],H[1],i,N,t[0],t[1:2],t[2:3],t[3],t[4]);ky[m]=t[4][j]
    return W(v,h,li,lj,ray,ky)
def evolve(v,h,n):
    N=len(v);h=h[None].copy();K=np.zeros(N);z=lambda:(np.zeros(N),np.zeros((1,N)),np.zeros((1,N)),np.zeros(N),np.zeros(N))
    for i in range(n):
        d=v[i+1]-v[i];a=z();geo(v,h,K,i,N,*a);b=z();geo(v,h+d*a[4]*a[2],K+d*a[4],i+1,N,*b);h=h+d*(a[4]*a[2]+b[4]*b[2])/2;K=K+d*(a[4]+b[4])/2
    return h[0],K
def solve(v,H,w,w0,li,lj,dust=False):
    N=len(v);KK,L,NU,R=background(v,H);dv=np.diff(v);cells=[(k,c) for k in range(li) for c in range(k,lj)];ia={x:n for n,x in enumerate([(i,c) for i in range(li+1) for c in range(i,lj)])};ib={x:n for n,x in enumerate([(j,k) for k in range(li) for j in range(k+1,lj+1)])};off=[x for x in cells if x[1]>x[0]]
    nA,nB,nP=len(ia),len(ib),len(off);cost=np.zeros(nA);nor=np.zeros(nA)
    for (i,c),n in ia.items():
        for j in (c,c+1):
            if j>i: cost[n]+=.5*w[i,j]/L[i,j]**2;nor[n]+=.5*w0[i,j]/L[i,j]**2
    k,c=np.array(off).T;n=np.arange(nP);av=lambda Q:(Q[k,c]+Q[k,c+1]+Q[k+1,c+1]+Q[k+1,c])/4
    a0=np.array([ia[x] for x in off]);a1=np.array([ia[x[0]+1,x[1]] for x in off]);b0=np.array([ib[x[1],x[0]] for x in off]);b1=np.array([ib[x[1]+1,x[0]] for x in off]);S=lambda i0,i1,s0,s1,m:sp.csr_matrix((np.r_[s0*np.ones(nP),s1*np.ones(nP)],(np.r_[n,n],np.r_[i0,i1])),(nP,m))
    A=cp.Variable(nA);B=cp.Variable(nB);kk=np.arange(li);D1=sp.csr_matrix((np.ones(li),(kk,[ia[q,q] for q in kk])),(li,nA));D2=sp.csr_matrix((np.ones(li),(kk,[ib[q+1,q] for q in kk])),(li,nB));sc=nor.max()
    con=[A>=0,B>=0,D1@A==D2@B,(nor/sc)@A==1];mA=S(a0,a1,-1.,1.,nA);mB=S(b0,b1,-1.,1.,nB)
    if dust: con+=[mA@A==0,mB@B==0]
    else:
        P=cp.Variable(nP);a=S(a0,a1,.5,.5,nA)@A;b=S(b0,b1,.5,.5,nB)@B;con+=[mA@A==-cp.multiply(2*av(L)/av(R)*dv[k],P),mB@B==cp.multiply(2*av(NU)/av(R)*dv[c],P),cp.SOC(a+b,cp.vstack([2*P,a-b]),axis=0)]
    pb=cp.Problem(cp.Minimize((cost/sc)@A),con);
    try: pb.solve(solver=cp.CLARABEL)
    except cp.error.SolverError: return None
    return pb.value if pb.status[:7]=='optimal' else None
class Q2:
    def __init__(s,kind,N):
        s.x,s.v=grid(kind,N,{'unif':1,'center':1e-2,'ray':3e-2}[kind]);s.F=1;G=(N-1)//16;s.li=np.array([16,11,6])*G;s.lj=np.array([16,16,16])*G;s.w0=WK(s.v,0*s.v,s.li,s.lj)[0]
    H=Prob.H
    def ev(s,p,mode='both'):
        h=s.H(p);h=h/np.abs(h).max();x=1-10**(-2/(1+np.exp(-p[-1])));t=thr(s.v,h,24);h=x*t*h;w,K=WK(s.v,h[0],s.li,s.lj)
        if not np.isfinite(w).all(): return None
        return [(K[m],None if mode=='dust' else solve(s.v,h,w[m],s.w0[m],s.li[m],s.lj[m]),solve(s.v,h,w[m],s.w0[m],s.li[m],s.lj[m],True)) for m in range(3)],x
def ob(r):
    if r is None: return 50.
    q=[b for K,b,_ in r[0] if b is not None and .1<K<2.5];return min(q) if q else 50.
if __name__=='__main__':
    kind,seed,ne=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);P=Q2(kind,17);rng=np.random.default_rng(seed);t0=time.time()
    b=cma(lambda p:ob(P.ev(p)),rng.normal(size=13),.7,ne,rng);o=dict(key=[kind,seed],best=b[0],p=list(b[1]),fine=[])
    for N in (17,33,49):
        r=Q2(kind,N).ev(b[1]);o['fine'].append(None if r is None else dict(N=N,x=r[1],J=ob(r),KSD=[[float(z) if z is not None else None for z in y] for y in r[0]]))
    o['t']=time.time()-t0;open('adv2.jsonl','a').write(json.dumps(o)+'\n');print(o['key'],round(b[0],4),[f and (f['N'],round(f['J'],4),np.round(np.array(f['KSD'],float),3).tolist()) for f in o['fine']],round(o['t']),flush=True)
