"""Third order: exact multilinear perturbation theory. Metric eta+sum_S e_S H_S exp(i k_S.x), e_i^2=0 (nilpotent), S subset of {1,2,3}.
H_S solves the vacuum equations at order S (de Donder driven solution). Then the null ray of the full metric; coefficient C3 of
e1e2e3 in d log(omega)/ds at resonance k_123.L=0.  Compared with the tree formula."""
import numpy as np, itertools
eta=np.diag([-1.,1,1,1]);L=np.array([1.,0,0,1])
class Alg:
    def __init__(s,N): s.N=N; s.n=1<<N; s.pairs=[(A,S^A,S) for S in range(s.n) for A in range(s.n) if A&S==A]
    def mul(s,x,y,sub):                       # x[S,...],y[S,...], einsum string on remaining indices
        i,o=sub.split('->');a,b=i.split(','); r=None
        for A,B,S in s.pairs:
            if not (np.any(x[A]) and np.any(y[B])): continue
            t=np.einsum(sub,x[A],y[B])
            if r is None: r=np.zeros((s.n,)+t.shape,complex)
            r[S]+=t
        return r
def solve(ks,As,order=None):
    N=len(ks);al=Alg(N);n=al.n;k=np.array([sum((ks[i] for i in range(N) if S>>i&1),np.zeros(4)) for S in range(n)])
    H=np.zeros((n,4,4),complex);H[0]=eta
    for i in range(N): H[1<<i]=As[i]
    def ricci(H):
        inv=np.zeros_like(H);inv[0]=eta;h=H.copy();h[0]=0
        for _ in range(N): 
            t=al.mul(inv,h,'ab,bc->ac'); inv=np.zeros_like(H) if t is None else -np.einsum('Sab,bc->Sac',t,eta); inv[0]+=eta
        dg=1j*np.einsum('Sm,Sab->Smab',k,H)        # dg[m,a,b]
        low=.5*(np.einsum('Sbsc->Ssbc',dg)+np.einsum('Scsb->Ssbc',dg)-dg)
        G=al.mul(inv,low,'as,sbc->abc'); dG=1j*np.einsum('Sm,Sabc->Smabc',k,G); tr=np.einsum('Saab->Sb',G)
        R=np.einsum('Saabc->Sbc',dG)-1j*np.einsum('Sc,Sb->Sbc',k,tr)
        return R+al.mul(tr,G,'s,sbc->bc')-al.mul(G,G,'acs,sab->bc'),inv
    for m in range(2,N+1):
        R,_=ricci(H)
        for S in range(n):
            if bin(S).count('1')==m: H[S]=-2*R[S]/(k[S]@eta@k[S])
    R,inv=ricci(H); return al,k,H,inv,R
def rate(al,k,H,inv):
    N,n=al.N,al.n; kap=k@L; full=n-1
    x=np.zeros((n,4),complex);p=np.zeros((n,4),complex);p[0]=eta@L;v=np.zeros((n,4),complex);v[0]=L
    def at(F):                                      # field F[S,...] evaluated on the ray
        out=np.zeros_like(F)
        for S in range(n):
            if not np.any(F[S]): continue
            y=1j*x@k[S]; y[0]=0      # exponential series
            t=np.zeros(n,complex);t[0]=1;e=t.copy()
            for j in range(1,N+1):
                t=al.mul(t,y,',->'); 
                if t is None: break
                t=t/j; e=e+t
            for B in range(n):
                if B&S==0: out[S|B]=out[S|B]+F[S]*e[B]
        return out
    dg=1j*np.einsum('Sm,Sab->Smab',k,H)
    for m in range(1,N+1):
        D=at(dg);I=at(inv); vv=al.mul(v,v,'a,b->ab'); f=.5*al.mul(D,vv,'mab,ab->m')
        for S in range(1,n):
            if bin(S).count('1')==m:
                if S==full: return -f[S][0]
                p[S]=f[S]/(1j*kap[S])
        vn=al.mul(I,p,'ab,b->a')
        for S in range(1,n):
            if bin(S).count('1')==m: v[S]=vn[S];x[S]=v[S]/(1j*kap[S])
def wv(rho,th,ph,sg,h):
    n=np.array([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)])
    et=np.array([0,np.cos(th)*np.cos(ph),np.cos(th)*np.sin(ph),-np.sin(th)]);ep=np.array([0,-np.sin(ph),np.cos(ph),0])
    return sg*np.r_[-rho,rho*n],et+1j*h*ep
def tree(ps,es):
    """light-cone data, spanning-tree sum. Returns pieces for the MHV-type helicity configuration."""
    d=np.array([p@L for p in ps]);Q=np.array([p[1]+1j*p[2] for p in ps]);z=Q/d
    lc=[e-p*(e@L)/(p@L) for p,e in zip(ps,es)]; hel=[1 if abs(l[2]-1j*l[1])<1e-6*(1+abs(l[1])) else -1 for l in lc]; ph=np.prod([l[1]**2 for l in lc])
    return d,z,hel,ph
if __name__=="__main__":
    rng=np.random.default_rng(3)
    # order-2 control against the proved formula
    def draw(N,hs):
        while True:
            th=rng.uniform(.3,2.6,N);ph=rng.uniform(0,6.28,N);sg=rng.choice([1,-1],N);rho=rng.uniform(.5,2,N)
            s=sum(sg[i]*rho[i]*(1-np.cos(th[i])) for i in range(N-1)); r=-s/(sg[-1]*(1-np.cos(th[-1])))
            if r>.2 and r<6: rho[-1]=r;break
        return zip(*[wv(rho[i],th[i],ph[i],sg[i],hs[i]) for i in range(N)])
    for N in (2,3,4):
        print("N =",N)
        for hs in itertools.product((1,-1),repeat=N):
          for rep in range(2):
            ps,es=draw(N,hs);al,k,H,inv,R=solve(ps,[np.outer(e,e) for e in es]);c3=rate(al,k,H,inv)
            d,z,hel,ph=tree(ps,es); K=(d*z).sum(); kT=k[-1][0]; out=[]
            if abs(sum(hel))==N-2 or N==2 and sum(hel)==0:
                maj=1 if sum(hel)>0 else -1
                for i in range(N):
                  if hel[i]==maj: continue
                  for conj in (0,1):
                    zz=z.conj() if conj else z
                    W=np.array([[0 if a==b else d[a]*d[b]*(zz[a]-zz[b]).conj()/(zz[a]-zz[b]) for b in range(N)] for a in range(N)])
                    Lap=np.diag(W.sum(1))-W; T=np.linalg.det(Lap[1:,1:]); 
                    for KK in (K,K.conj()): out.append(c3/(kT*d[i]**4/np.prod(d)**2*T/KK**2*ph))
            print(hs,"hel",hel,"residual Ricci %.1e"%abs(R[-1]).max(),"C=%s"%np.round(c3,6)," ratios",np.round(out,5))
