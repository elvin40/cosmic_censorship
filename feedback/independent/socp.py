"""Is the response of K(V,V) (or K(y,v)) nonnegative for EVERY added stress with T_uv=0, conserved, dominant energy condition?
Unknowns on the triangle: A=r^2T_vv, B=r^2T_yy, P=r^2 (chi_y chi_v): A_y=-2 lam P/r, B_v=2 nu P/r, P^2<=AB, B=A at the center. For a wave P^2=AB. Sum of waves: P^2<=AB.
Minimizes D = sum w*A over this cone (second-order cone program), normalization: int int A/(V-y)^2 = 1. Also dust: P=0."""
from mf import *
import cvxpy as cp,scipy.sparse as sp,sys
def background(v,H):
    N=len(v);F=H.shape[0];H=H.copy();K=np.zeros(N);LAM=np.zeros((N,N));NU=np.zeros((N,N));R=np.zeros((N,N));KK=np.zeros((N,N))
    r=np.zeros(N);p=np.zeros((F,N));t=np.zeros((F,N));g=np.zeros(N);c1=np.zeros(N);c2=np.zeros(N);t2=t.copy()
    for i in range(N):
        geo(v,H,K,i,N,r,p,t,g,c1);l=np.exp(-K[i:]);R[i,i:]=r[i:];LAM[i,i:]=l;KK[i,i:]=K[i:]
        gi=np.r_[0,np.cumsum(np.diff(r[i:])*(g[i+1:]+g[i:-1])/2)];NU[i,i:]=np.exp(-K[i])*np.r_[1,gi[1:]/r[i+1:]]
        if i==N-1: break
        d=v[i+1]-v[i];c1[:i+1]=0;Ha=H+d*c1*t;Ka=K+d*c1;geo(v,Ha,Ka,i+1,N,r,p,t2,g,c2);c2[:i+1]=0;K=K+d*(c1+c2)/2;H=H+d*(c1*t+c2*t2)/2
    return KK,LAM,NU,R
def weights(v,H,li,lj):
    """d K(label)/d theta^2(node)"""
    N=len(v);pr=[(i,j) for i in range(li+1) for j in range(i+1,lj+1)];w=np.zeros((N,N));ch=60
    for a in range(0,len(pr),ch):
        q=pr[a:a+ch];E=np.zeros((len(q),N,N))
        for m,(i,j) in enumerate(q): E[m,i,j]=1.
        c,K,k=resp(v,H,np.zeros((0,N)),np.array([li]),np.array([lj]),E);assert c==0
        for m,(i,j) in enumerate(q): w[i,j]=k[m,0]
    return w,K[0]
def solve(v,H,li=None,lj=None,dust=False,verbose=False):
    N=len(v);li=N-1 if li is None else li;lj=N-1 if lj is None else lj;w,K=weights(v,H,li,lj);KK,L,NU,R=background(v,H);dv=np.diff(v)
    cells=[(k,c) for k in range(li) for c in range(k,lj)];ia={x:n for n,x in enumerate([(i,c) for i in range(li+1) for c in range(i,lj)])};ib={x:n for n,x in enumerate([(j,k) for k in range(li) for j in range(k+1,lj+1)])};off=[x for x in cells if x[1]>x[0]]
    nA,nB,nP=len(ia),len(ib),len(off);cost=np.zeros(nA);nor=np.zeros(nA)
    for (i,c),n in ia.items():
        for j in (c,c+1):
            if j>i: cost[n]+=.5*w[i,j]/L[i,j]**2
        wy=(dv[i] if i<N-1 else 0)/2+(dv[i-1] if i else 0)/2
        if i<li: nor[n]=dv[c]*wy/(v[lj]-v[i])**2
    A=cp.Variable(nA);B=cp.Variable(nB);con=[A>=0,B>=0]
    M1=sp.lil_matrix((nP,nA));M2=sp.lil_matrix((nP,nB));c1=np.zeros(nP);c2=np.zeros(nP);SA=sp.lil_matrix((nP,nA));SB=sp.lil_matrix((nP,nB));D1=sp.lil_matrix((li,nA));D2=sp.lil_matrix((li,nB))
    for n,(k,c) in enumerate(off):
        M1[n,ia[k+1,c]]=1;M1[n,ia[k,c]]=-1;M2[n,ib[c+1,k]]=1;M2[n,ib[c,k]]=-1
        av=lambda Q:(Q[k,c]+Q[k,c+1]+Q[k+1,c+1]+Q[k+1,c])/4 if c>k+1 or True else 0
        rr=(R[k,c]+R[k,c+1]+R[k+1,c+1]+R[k+1,c])/4;c1[n]=2*av(L)/rr*dv[k];c2[n]=2*av(NU)/rr*dv[c];SA[n,ia[k,c]]=SA[n,ia[k+1,c]]=.5;SB[n,ib[c,k]]=SB[n,ib[c+1,k]]=.5
    for k in range(li): D1[k,ia[k,k]]=1;D2[k,ib[k+1,k]]=1
    con+=[D1.tocsr()@A==D2.tocsr()@B,nor@A==1]
    if dust: con+=[M1.tocsr()@A==0,M2.tocsr()@B==0]
    else:
        P=cp.Variable(nP);a=SA.tocsr()@A;b=SB.tocsr()@B;con+=[M1.tocsr()@A==-cp.multiply(c1,P),M2.tocsr()@B==cp.multiply(c2,P),cp.SOC(a+b,cp.vstack([2*P,a-b]),axis=0)]
    pb=cp.Problem(cp.Minimize(cost@A),con);pb.solve(solver=cp.CLARABEL);A_=np.zeros((N,N-1))
    for (i,c),n in ia.items(): A_[i,c]=A.value[n]
    return pb.value,K,pb.status,A_,w,L,R
if __name__=='__main__':
    sys.path.insert(0,'../order_proof');import two
    for N in (25,41):
        v=np.linspace(0,1,N)
        for nm,h in (('zero',lambda v:0*v),('lin',lambda v:v),('two',lambda v:two.FAM['two'](2.5*v)),('packet',lambda v:two.FAM['packet'](2.5*v)),('core',lambda v:two.FAM['core'](2.5*v))):
            for x in ((.5,) if nm=='zero' else (.5,.9,.97)):
                H=h(v)[None]
                if nm!='zero': H=H*x*thr(v,H)
                a=solve(v,H);b=solve(v,H,dust=True);print(N,nm,x,'K %.3f'%a[1],'min D: conserved %.4f %s | dust %.4f'%(a[0],a[2],b[0]),'min point weight %.3f'%(a[4]/np.maximum(a[4].max(),1e-99)).min(),flush=True)
