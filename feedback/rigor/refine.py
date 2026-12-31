"""Newton steps with exact integer residuals and floating-point linear solves. State (integers over 2^e) is saved after every step; a run resumes from out if it exists.
args: start.npz|refa out.pkl M N e steps"""
import sys,os,pickle,time
from exact import *
from spec import load
def solve(s,mu,C,R,it=400,rtol=1e-9):
    """floating-point solution (l,dw) of the linearized equation D(S Omega)(l,dw)=-R"""
    ig=np.flatnonzero(s.pack(np.array([0*s.mask[0]]*3+[(s.m==1)&(s.n==0)]).astype(complex)))[0]; f=s.grid(C); da=s.pack(s.Oinv(mu,s.DO(C)+s.G1(C))); r=s.pack(s.Oinv(mu,s.proj(R))); sc=np.linalg.norm(r); r/=sc; cnt=[0]
    def mv(x): y=x.copy(); l=y[ig]; y[ig]=0; return y+s.pack(s.Oinv(mu,s.A(mu,f,s.unpack(y))))+l*da
    x,_=gmres(LinearOperator((s.size,)*2,matvec=mv,dtype=float),-r,rtol=rtol,restart=it,maxiter=1,callback=lambda _:cnt.__setitem__(0,cnt[0]+1),callback_type='pr_norm'); l=x[ig]; x[ig]=0; return l*sc,s.unpack(x)*sc,cnt[0]
def tofloat(w,e): f=np.vectorize(lambda x:float(Fr(int(x),2**e)),otypes=[float]); return np.array([f(a)+1j*f(b) for a,b in w])
def digits(w,mi,e):
    """2K, mu, <a> of the approximate solution, 40 digits (arb, from exact data)"""
    flint.ctx.prec=400; mu=flint.arb(flint.fmpq(mi,2**e)); N=w[0][0].shape[1]; v=sum((1 if n==0 else 2*(1 if n%4==0 else -1))*int(w[2][0][0,n]) for n in range(0,N,2)); K=2*flint.arb.pi()*(mu-flint.arb(flint.fmpq(v,2**e))); return 2*K,mu,1-2*flint.arb.pi()*mu/K
def report(r,e,ks=((1,1),(Fr(65,64),Fr(11,10)),(Fr(65,64),Fr(5,4)))): return {tuple(map(str,k)):[up(v) for v in upnorm(r,4*2**(2*e),*k)] for k in ks}
if __name__=='__main__':
    src,out,M,N,e,st=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7]); s=RT(M,N)
    if os.path.exists(out): d=pickle.load(open(out,'rb')); assert d['e']==e; w,mi=d['w'],d['mu']
    else: mu,C=load(src); w,mi=to_int(s.proj(pad(C,M,N)),mu,e)
    w[3][0][1,0]=0                                       # gauge
    for j in range(st+1):
        t=time.time(); r=residual(w,mi,e); n=report(r,e); print('step',j,'rigorous l1 norms of S Omega',{k:'%.3e'%sum(v) for k,v in n.items()},'2K',digits(w,mi,e)[0].str(40,radius=False),'time %.0f'%(time.time()-t),flush=True)
        pickle.dump(dict(w=w,mu=mi,e=e,norms=n),open(out+'.tmp','wb')); os.replace(out+'.tmp',out)
        if j==st: break
        big=max(max(abs(int(x)) for x in p.ravel()) for q in r for p in q); g=np.vectorize(lambda x:float(Fr(int(x),big)),otypes=[float]); R=np.array([g(p[0][:M,:N])+1j*g(p[1][:M,:N]) for p in r]); sc=Fr(big,4*2**(2*e)); l,D,c=solve(s,float(Fr(mi,2**e)),tofloat(w,e),R); q=lambda x:int(round(Fr(float(x))*sc*2**e)); Q=np.vectorize(q,otypes=[object])
        mi+=q(l); D=s.proj(D); w=[(a+Q(z.real),b+Q(z.imag)) for (a,b),z in zip(w,D)]; print('   correction %.2e gmres %d time %.0f'%(np.linalg.norm(D)*float(sc),c,time.time()-t),flush=True)
