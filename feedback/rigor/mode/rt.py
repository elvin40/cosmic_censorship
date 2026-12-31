"""Reiterer-Trubowitz (RT, arXiv:1203.3766) formulation at D=4 in floating point: S Omega^+(mu,w) = O_mu w + mu S Gamma_1 w + S Xi Gamma_2(w,w) = 0.
Fields w=(w1..w4) as arrays (4,M,N) of coefficients v_mn, m,n>=0, of sum_{m,n in Z} v_mn exp(i m tau/2) cos(n theta), xi=cos theta. w1..w3: m even; w4: m odd; w1: n odd.
Half a period of the solution (phi -> -phi) is tau -> tau+2 pi. Gauge: Re (w4)_{10}=0."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS'): os.environ.setdefault(k,'4')
import numpy as np, re, scipy.fft as sf
from scipy.sparse.linalg import gmres, LinearOperator
def load_refa(f='ref/RefA.dat'):
    s=open(f).read(); mu=int(re.search(r'coeff (-?\d+)',s).group(1))*2.**int(re.search(r'TwoExp (-?\d+)',s).group(1)); out=[]
    for p in s.split('\nField\n')[1:]:
        g=lambda k:int(re.search(k+r' (-?\d+)',p).group(1)); z=[complex(int(a),int(b)) for a,b in re.findall(r'\((-?\d+),(-?\d+)\)',p)]; out.append(np.array(z).reshape(g('num_m'),g('num_n'))*2.**g('TwoExp'))
    return mu,np.array(out)
par=lambda C:C*(1-2*(np.arange(C.shape[-1])%2))
def DA(C,p=1):
    """(1+xi)d_xi+1 for p=1 ; xi d_xi+1 for p=2"""
    n=np.arange(C.shape[-1]); k=n*C; T=np.empty_like(k)
    for q in range(p): T[...,q::p]=np.cumsum(k[...,q::p][...,::-1],-1)[...,::-1]
    return C+2*T-k
def divxi(C):                                            # plain recursion o_k = 2 C_{k+1} - o_{k+2}
    N=C.shape[-1]; o=np.zeros_like(C)
    for k in range(N-2,-1,-1): o[...,k]=2*C[...,k+1]-(o[...,k+2] if k+2<N else 0)
    return o
class RT:
    def __init__(s,M,N):
        s.M,s.N=M,N; m=np.arange(M)[:,None]; n=np.arange(N)[None]; s.m,s.n=m,n
        s.mask=np.array([(m%2==0)&(n%2==1),(m%2==0)&(n>=0),(m%2==0)&(n>=0),(m%2==1)&(n>=0)]); re=s.mask.copy(); im=s.mask&(m>0); s.mre,s.mim=re,im
        s.nre=re.sum(); s.size=int(re.sum()+im.sum()); s.Gt=sf.next_fast_len(3*M); s.Gx=sf.next_fast_len(3*N//2+1,real=True)*1
    def pack(s,C): return np.r_[C.real[s.mre],C.imag[s.mim]]
    def unpack(s,x): C=np.zeros((4,s.M,s.N),complex); C.real[s.mre]=x[:s.nre]; C.imag[s.mim]=x[s.nre:]; return C
    def grid(s,C):
        """values at tau_j=4 pi j/Gt and theta_k=pi k/Gx, k=0..Gx"""
        F=np.zeros(C.shape[:-1]+(s.Gx+1,),complex); F[...,:s.N]=C; F=sf.dct(F.real,1,axis=-1)+1j*sf.dct(F.imag,1,axis=-1)   # v0+2 sum vn cos
        return sf.irfft(F,s.Gt,axis=-2,norm='forward')
    def coef(s,f,N=None):
        F=sf.rfft(f,axis=-2,norm='forward')[...,:s.M,:]; return (sf.dct(F.real,1,axis=-1)+1j*sf.dct(F.imag,1,axis=-1))[...,:s.N]/(2*s.Gx)
    def quad(s,f,g=None):
        """S Xi Gamma_2 : f grid values (and the derivative in direction g)"""
        P=lambda z:z[...,::-1]; a,b,c,d=f; B,C,D=-P(b),-P(c),-P(d)
        def q(a,b,c,d,B,C,D,A_,b_,c_,d_,B_,C_,D_):
            aa=a*A_; ab=a*b_+b*A_; aB=a*B_+B*A_; aC=a*C_+C*A_; bb=b*b_; bB=b*B_+B*b_; Cb=C*b_+b*C_; BB=B*B_; CB=C*B_+B*C_
            return np.array([aa-ab-3*aB+2*aC+bb-bB-2*Cb+BB+2*CB-4*D*D_, aa-ab-aB+bb-3*bB+BB, -aa+ab+aB-bb+bB-BB-2*(D*d_+d*D_), -2*(D*b_+b*D_)-2*(d*B_+B*d_)])/4
        v=(a,b,c,d,B,C,D)
        if g is None: return q(*v,*v)
        w=(*g,-P(g[1]),-P(g[2]),-P(g[3])); return 2*q(*v,*w)
    def proj(s,C): C=C*s.mask; C[:,0]=C[:,0].real; return C
    def G1(s,C): o=np.zeros_like(C); o[1]=C[0]+C[1]-par(C[1]); o[2]=-C[0]; o[3]=C[3]-par(C[3]); return divxi(o)
    def DO(s,C): return np.concatenate([DA(C[:1],2),DA(C[1:])])
    def O(s,mu,C): return .5j*s.m*C+mu*s.DO(C)
    def Oinv(s,mu,C):
        """O_mu^{-1}=I[p,f] L^{-1}(1+B[p,-1])"""
        o=np.empty_like(C)
        for i,p in ((slice(0,1),2),(slice(1,4),1)):
            X=C[i].copy(); X[...,:-p]-=C[i][...,p:]; S_=float(os.environ.get('SH','0')); L=.5j*s.m+mu*(s.n+1)+S_; f=(-.5j*s.m+mu*(s.n+(1 if p==2 else 0))-S_)/L; X=X/L
            for k in range(s.N-p-1,-1,-1): X[...,k]-=f[:,k]*X[...,k+p]
            o[i]=X
        return o
    def F(s,mu,C): return s.proj(s.O(mu,C)+mu*s.G1(C)+s.coef(s.quad(s.grid(C))))
    def A(s,mu,f,C): return s.proj(mu*s.G1(C)+s.coef(s.quad(f,s.grid(C))))        # f = grid(reference)
    def K(s,mu,C): n=s.n[0]; w=np.where(n==0,1.,2*np.cos(n*np.pi/2)); return 2*np.pi*(mu-(C[2,0].real@w))
    def newton(s,mu,C,it=8,tol=1e-12,verb=True,res=None):
        """Newton-GMRES, preconditioned with O_mu^{-1}. The unknown Re(w4)_10 is replaced by d mu. res: optional more precise residual"""
        ig=np.flatnonzero(s.pack(np.array([0*s.mask[0]]*3+[(s.m==1)&(s.n==0)]).astype(complex)))[0]
        for j in range(it):
            R=s.Oinv(mu,s.F(mu,C)); r=s.pack(R); f=s.grid(C); da=s.pack(s.Oinv(mu,s.DO(C)+s.G1(C)))
            def mv(x): y=x.copy(); l=y[ig]; y[ig]=0; return y+s.pack(s.Oinv(mu,s.A(mu,f,s.unpack(y))))+l*da
            cnt=[0]; x,info=gmres(LinearOperator((s.size,)*2,matvec=mv,dtype=float),-r,rtol=1e-6 if j<3 else 1e-9,restart=400,maxiter=2,callback=lambda _:cnt.__setitem__(0,cnt[0]+1),callback_type='pr_norm')
            l=x[ig]; x[ig]=0; nr,nx=np.linalg.norm(r),np.linalg.norm(np.r_[x,l]); lam=min(1,1./nx)
            while lam>1e-3 and nx>.1 and np.linalg.norm(s.pack(s.Oinv(mu+lam*l,s.F(mu+lam*l,C+lam*s.unpack(x)))))>nr*(1-.1*lam) and nr>1e-10: lam/=2
            mu+=lam*l; C=C+lam*s.unpack(x)
            if verb: print('  it %d |O^-1 F| %.3e step %.2e lam %.3g mu %.12f 2K %.12f gmres %d'%(j,nr,nx,lam,mu,2*s.K(mu,C),cnt[0]),flush=True)
            if nx<tol: break
        return mu,C
def pad(C,M,N): o=np.zeros((4,M,N),complex); a,b=min(M,C.shape[1]),min(N,C.shape[2]); o[:,:a,:b]=C[:,:a,:b]; return o
cab=lambda z:abs(z.real)+abs(z.imag)
def weights(M,N,k1,k2): m,n=np.arange(M)[:,None],np.arange(N)[None]; return np.where(m==0,1,2)*np.where(n==0,1,2)*k1**m*k2**n
def norm(C,k1=65/64,k2=1.25): return (cab(C)*weights(*C.shape[-2:],k1,k2)).sum((-1,-2))
if __name__=='__main__':
    mu,C=load_refa(); print('RefA',C.shape,mu,'l1 norm',norm(C).sum(),'RT print',3693/256); s=RT(82,202); C=pad(C,82,202); F=s.F(mu,C); print('2K',2*s.K(mu,C))   # the weighted norm of F needs exact arithmetic (weights up to 1.25^200), see exact.py
    X=np.random.randn(s.size); X=s.unpack(X); print('O Oinv',abs(s.O(mu,s.Oinv(mu,X))-X).max()); print('unweighted residual',norm(F,1,1).sum())
    g=np.random.randn(s.size); g=s.unpack(g)*np.exp(-.3*s.n-.3*s.m); e=1e-5; f=s.grid(C); d=(s.F(mu,C+e*g)-s.F(mu,C-e*g))/2/e-s.O(mu,g)-s.A(mu,f,g); print('derivative check',abs(d).max())
    s=RT(48,128); mu,C=s.newton(mu,pad(load_refa()[1],48,128)); assert abs(2*s.K(mu,C)-3.4454524022278213)<1e-9
