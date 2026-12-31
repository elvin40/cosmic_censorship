"""High-precision version of trace_static.py: global Chebyshev collocation on [0,1] in mpmath. Static profiles h (solutions of (1.1): K; others: polynomials). Label of the center, constants removed.
Checks sum_j(lam_j-lam0_j)=T1:=3[a_C+int aB/x^2 dx].   usage: trace_mp.py n dps names"""
import os,sys,time; sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../ladder',D+'/../cone_from_equation']
import numpy as np, mpmath as mp
def grid(n):
    N=n-1; c=[mp.cos(mp.pi*(N-i)/N) for i in range(n)]; x=[(1+q)/2 for q in c]; w=[mp.mpf((-1)**i)*(mp.mpf(1)/2 if i in(0,N) else 1) for i in range(n)]
    Df=mp.matrix(n); 
    for i in range(n):
        for j in range(n):
            if i!=j: Df[i,j]=w[j]/w[i]/(x[i]-x[j])
        Df[i,i]=-mp.fsum(Df[i,j] for j in range(n) if j!=i)
    V=mp.matrix(n); W=mp.matrix(n)                      # monomials would be ill conditioned; Chebyshev values and integrals from 0
    for i in range(n):
        th=mp.pi*(N-i)/N; T=[mp.cos(k*th) for k in range(n+1)]; F=lambda k,T:T[1] if k==0 else (T[2]/4 if k==1 else (T[k+1]/(k+1)-T[k-1]/(k-1))/2)
        T0=[mp.mpf((-1)**k) for k in range(n+1)]
        for k in range(n): V[i,k]=T[k]; W[i,k]=(F(k,T)-F(k,T0))/2
    I=(mp.lu_solve(V.T,W.T)).T if False else W*mp.inverse(V); return x,Df,I
def npm(M): return np.array(M.tolist(),dtype=object)
class G:
    def __init__(s,n): x,Df,I=grid(n); s.n=n; s.x=np.array(x,dtype=object); s.D=npm(Df); s.I=npm(I); s.I[0]=s.I[0]*0; s.xi=np.array([mp.mpf(0)]+[1/q for q in x[1:]],dtype=object); s.A=s.I*s.xi[:,None]; s.A[0,0]=mp.mpf(1); s.E=np.array([[mp.mpf(i==j) for j in range(n)] for i in range(n)],dtype=object)
    def f(s,h):
        ex=np.frompyfunc(mp.exp,1,1); t=h-s.A@h; L=s.I@(t*t*s.xi); g=ex(L); gb=s.A@g; G=g/gb[-1]; B=gb/gb[-1]; return t,G,B
    def ops(s,h):
        t,G,B=s.f(h); a=G/B-1; hx=s.D@h; f=(B-s.x)*hx+(G-B)*t*s.xi; Th=s.E-s.A; Ga=s.I@((2*t*s.xi)[:,None]*Th); AG=(s.A@(G[:,None]*Ga)); m=Ga-AG/B[:,None]        # Ga=dlog g, dgb/gb=AG/B
        b=AG/B[:,None]-(AG/B[:,None])[-1][None,:]; dB=B[:,None]*b; dG=G[:,None]*(m+b)
        J=(B-s.x)[:,None]*s.D+(hx-t*s.xi)[:,None]*dB+(t*s.xi)[:,None]*dG+((G-B)*s.xi)[:,None]*Th; V=B*hx+(G-B)*t*s.xi; M=-b[0]; return f,J,J+np.outer(V,M),a,B,t,V        # label of the center: b(0)=0
def tolist(M): return mp.matrix(M.tolist())
def solve(g,K):
    from kernel import selfsim
    x,th,a,B,sg=selfsim(K); r=np.r_[0:3996]; P=np.polynomial.Chebyshev.fit(np.r_[-x[r],x[r]],np.r_[(sg/x)[r],(sg/x)[r]],36,domain=[-1,1]); Q=P.integ(); y=np.array([float(q) for q in g.x]); h=np.array([mp.mpf(float(v)) for v in Q(y)-Q(0)],dtype=object)
    for it in range(9):
        f,J,*_=g.ops(h); R=(f-f[0])[1:]; q=J[1:,1:]-J[:1,1:]; d=mp.lu_solve(tolist(q),mp.matrix(R.tolist())); d=np.array(list(d),dtype=object); h=h.copy(); h[1:]-=d; e=max(abs(v) for v in d)
        if e<mp.mpf(10)**(-mp.mp.dps*2//3): break
    print('  K',K,'Newton steps',it+1,'last',mp.nstr(e,3),'c^2',mp.nstr(f[0]**2,15),flush=True); return h
PR={'K1':1/3,'K2':.5761319757,'K3':.6968848,'x':[1],'2x':[2],'x-1.5x2':[1,-1.5],'2x2':[0,2],'1.5x-3x2+x3':[1.5,-3,1],'.5x-2x3':[.5,0,-2]}
def rates(n,nm):
    g=G(n); p=PR[nm]
    h=solve(g,p) if nm[0]=='K' else sum(mp.mpf(q)*g.x**(j+1) for j,q in enumerate(p)); f,J,Jc,a,B,t,V=g.ops(h); q=Jc[1:,1:]-Jc[:1,1:]; w=mp.eig(tolist(q),left=False,right=False); w=sorted(w,key=lambda z:-z.real)
    r=a*B*g.xi**2; r[0]=(g.D@(g.D@a))[0]/2*B[0]; T=3*(a[-1]+(g.I@r)[-1]); return w,a[-1],T
if __name__=='__main__':
    n,dps=int(sys.argv[1]),int(sys.argv[2]); mp.mp.dps=dps
    for nm in sys.argv[3:]:
        t0=time.time(); w1,_,_=rates(n-8,nm); w,aC,T=rates(n,nm); k=0; S=[]; s=mp.mpf(0)
        while k<n-9 and min(abs(w[k]-v) for v in w1)<1e-6*(1+abs(w[k])): s+=mp.re(w[k])-(2*aC-1-k*(1-aC)); S.append(s); k+=1
        print('%-12s a_C %s T1 %s converged %d (%.0f s)\n  rates %s\n  partial sums %s'%(nm,mp.nstr(aC,8),mp.nstr(T,10),k,time.time()-t0,' '.join(mp.nstr(mp.mpc(q),5) if abs(mp.im(q))>1e-9 else mp.nstr(mp.re(q),6) for q in w[:k]),' '.join(mp.nstr(q,6) for q in S)),flush=True)
