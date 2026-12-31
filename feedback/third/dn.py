"""Interior from the central field alone, in double null similarity coordinates.
u = proper time at the center (singular point at 0), v=u at the center, tau=-log(-u), w=-log(v/u) (w=0 center, w=inf cone C), X=2r/|u|.
  X_w=X_tau-X+gb=:L, ph_w=L th/X, gb_w=L(g-gb)/X, g_w=L g th^2/X, h_w=h_tau-(g-gb)th/X ; g=1 at the center.
h, ph antiperiodic in tau with H; X, g, gb periodic with H. Lines w=const are timelike for every solution.
Residual: h on the line w1 minus the analytic series at C that belongs to ph on C."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS'): os.environ.setdefault(k,'1')
import numpy as np
class DN:
    def __init__(s,K,nt=64,ymatch=.12,o0=10,oC=10,cfl=1.2,w0=.04):
        s.K=K; s.nt=nt; s.ym=ymatch; s.o0=o0; s.oC=oC; s.cfl=cfl; s.w0=w0; s.tau=np.arange(nt)/nt
        w=np.pi*np.arange(1,2*K,2); s.w=w; s.Od=np.c_[np.cos(np.outer(s.tau,w)),np.sin(np.outer(s.tau,w))]
        k=np.fft.fftfreq(nt,1/nt); k2=k.copy(); k2[nt//2]=0; F=np.fft.fft(np.eye(nt),axis=0); s.DE=np.real(np.fft.ifft(2j*np.pi*k2[:,None]*F,axis=0))
        e=np.exp(1j*np.pi*s.tau); s.Dd=np.real(e[:,None]*np.fft.ifft(1j*np.pi*(2*k+1)[:,None]*np.fft.fft(np.conj(e)[:,None]*np.eye(nt),axis=0),axis=0)); s.k=k
        km=(nt//3); fl=np.exp(-36*(np.abs(2*k+1)/(nt+1))**16); s.Fd=np.real(e[:,None]*np.fft.ifft(fl[:,None]*np.fft.fft(np.conj(e)[:,None]*np.eye(nt),axis=0),axis=0))
        fl=np.exp(-36*(np.abs(2*k)/nt)**16); s.Fe=np.real(np.fft.ifft(fl[:,None]*F,axis=0)); s.F1=np.array([s.Fe,s.Fd,s.Fd,s.Fe,s.Fe])
        s.PO=s.Od.T*2/nt
    def center(s,A,H):
        h=[A];ph=[A];G=[1+0*A];B=[1+0*A];th=[0*A];M=[0*A];qq=[]
        for k in range(s.o0):
            q=sum((th[i]*th[k+1-i] for i in range(1,k+1)),0*A); qq.append(q)
            r=(s.Dd@h[k])/H+k*h[k]-sum((B[j]*(k-j+1)*h[k-j+1] for j in range(1,k+1)),0*A)-sum((M[i]*th[k+1-i] for i in range(1,k+1)),0*A)
            h.append(r/(k+1)); ph.append(h[-1]/(k+2)); th.append(h[-1]-ph[-1]); G.append(sum(G[j]*qq[k-j] for j in range(k+1))/(k+1)); B.append(G[-1]/(k+2)); M.append(G[-1]-B[-1])
        return h,ph,G,B
    def rhs(s,Y,H):
        X,h,ph,g,b=Y; th=(h-ph)/X; M=(g-b)/X; L=(s.DE@X)/H-X+b
        return np.array([L,(s.Dd@h)/H-(g-b)*th,L*th*1.,L*g*th*th*X,L*M])
    def march(s,c,H,ws,keep=False):
        """c: (2K,n) coefficients of the central field, H: (n,). Returns the fields on the lines ws (list of 5 x nt x n)"""
        A=s.Od@c; co=s.center(A,H); p=lambda c,X:sum(z*X**i for i,z in enumerate(c)); X=0*A; n=8; dw=s.w0/n; f=lambda X:(s.DE@X)/H-X+p(co[3],X)
        for i in range(n): k1=f(X);k2=f(X+dw/2*k1);k3=f(X+dw/2*k2);k4=f(X+dw*k3);X=X+dw/6*(k1+2*k2+2*k3+k4)
        Y=np.array([X]+[p(z,X) for z in co]); w=s.w0; out=[]; hm=s.cfl*float(np.min(H))/(np.pi*s.nt)
        for w1 in ws:
            while w<w1-1e-12:
                d=min(hm,.25*w,w1-w); k1=s.rhs(Y,H);k2=s.rhs(Y+d/2*k1,H);k3=s.rhs(Y+d/2*k2,H);k4=s.rhs(Y+d*k3,H); Y=Y+d/6*(k1+2*k2+2*k3+k4); w+=d; Y=np.matmul(s.F1,Y)
                if keep: out.append((w,Y.copy()))
            if not keep: out.append(Y.copy())
        return out
    def cone(s,Y,H):
        """one column. X_C, ph on C, t(tau), a, series of h in y"""
        X,h,ph,g,b=Y; I=np.eye(s.nt); D=s.DE/H; q=b.copy(); d=0*X
        L=D@X-X+b; m=(g-b)/X; d=np.linalg.solve(D-np.diag(1-m),-L)                 # X_C-X, first order
        XC=X+d; e=d/X; F=ph+(h-ph)*e; bC=b+(g-b)*e; dt=bC/XC                              # dt/dtau; mean 1
        Dt=lambda M:M/dt[:,None]; De=Dt(D); Do=Dt(s.Dd/H)
        dp=Do@F; N=np.linalg.solve(De-np.diag(1+dp**2),-np.ones(s.nt)); a=1/N-1; th0=np.linalg.solve(Do-np.diag(a),-dp)
        h=[F+th0];ph=[F];G=[1+a];B=[1+0*a];M=[a];th=[th0];W=a*th0;T2=[]; conv=lambda X,Y,k:sum(X[j]*Y[k-j] for j in range(k+1))
        for k in range(1,s.oC+1):
            T2.append(conv(th,th,k-1)); Q=sum(G[j]*T2[k-1-j] for j in range(k)); ph.append(((k-1)*ph[k-1]-th[k-1])/k); B.append(((k-1)*B[k-1]-M[k-1])/k); G.append(((k-1)*G[k-1]-Q)/k); M.append(G[k]-B[k])
            R=W+sum(M[j]*th[k-j] for j in range(1,k+1))-a*ph[k]-sum((B[j]*(k-j+1)*h[k-j+1] for j in range(2,k+1)),0*a)
            h.append(np.linalg.solve(Do-np.diag((k+1)*a-k),R)); th.append(h[k]-ph[k]); W=W+conv(M,th,k)
        return dict(XC=XC,F=F,a=a,am=(a*dt).mean(),h=h,dt=dt,y2=np.abs(e).max(),bC=bC)
    def lines(s,c,H,w2max=60):
        """w1: smallest line with max y<=ym ; w2: line with y about 1e-4. From one march with a coarse search"""
        L=s.march(c[:,None],np.array([H]),[w2max],keep=True); w=np.array([q[0] for q in L]); X=np.array([q[1][0][:,0] for q in L]); XC=X[-1]; y=(1-X/XC).max(1)
        if not np.isfinite(y).all() or X.max()>1e6: raise FloatingPointError('no cone')
        i=np.argmax(y<=s.ym); j=np.argmax(y<=3e-4) or len(y)-1; return w[i],w[j]
    def res(s,U,w1,w2):
        """U:(2K+1,n), last row log H"""
        H=np.exp(U[-1]); Y1,Y2=s.march(U[:-1],H,[w1,w2]); n=U.shape[1]; R=np.full((s.nt,n),np.nan); inf=[None]*n
        for i in range(n):
            if not np.isfinite(Y2[...,i]).all(): continue
            try: q=s.cone(Y2[...,i],H[i])
            except np.linalg.LinAlgError: continue
            y=1-Y1[0,:,i]/q['XC']; S=sum(z*y**k for k,z in enumerate(q['h'])); R[:,i]=Y1[1,:,i]-S; q['y1']=(y.min(),y.max()); q['last']=np.abs(q['h'][-1]*y**s.oC).max(); inf[i]=q
        return R/np.sqrt(s.nt),inf
    def tangent(s,c): K=s.K; t=np.r_[c[K:]*s.w,-c[:K]*s.w]; return t/np.linalg.norm(t)
    def newton(s,c,H,it=20,verb=False,tol=1e-9,maxstep=.5,eps=1e-6,stop=None):
        u=np.r_[c,np.log(H)]; w1,w2=s.lines(c,H); n=len(u); r0=None; tr=[]
        for i in range(it):
            U=u[:,None]+np.c_[np.zeros(n),eps*np.eye(n)]; R,inf=s.res(U,w1,w2)
            if not np.isfinite(R).all(): return u,tr,'nan'
            r=R[:,0]; J=(R[:,1:]-r[:,None])/eps; nr=np.linalg.norm(r); T=np.r_[s.tangent(u[:-1]),0]; U_,S_,V_=np.linalg.svd(np.vstack([J,T]),full_matrices=False); g=U_.T@np.r_[r,0]
            tr.append((nr,np.exp(u[-1])*2,inf[0]['am'],inf[0]['last'],S_[-1],S_[0]))
            if verb: print('  it %2d res %.3e P %.6f a %.6f last %.1e sv %.1e %.1e'%(i,*tr[-1]),'w',round(w1,2),round(w2,2),'y1',np.round(inf[0]['y1'],3),flush=True)
            if nr<tol: return u,tr,'ok'
            # trial steps in one batch: damped (Levenberg) and scaled
            C=[]
            for mu in S_[0]*np.r_[0,1e-6,1e-5,1e-4,1e-3,1e-2,1e-1]:
                d=-V_.T@(g*S_/(S_**2+mu**2)); nd=np.linalg.norm(d); C+= [d*min(1,maxstep/nd)*q for q in (1,.3,.1)]
            C=np.array(C).T; Q,_=s.res(u[:,None]+C,w1,w2); q=np.where(np.isfinite(Q).all(0),np.linalg.norm(np.nan_to_num(Q),axis=0),np.inf); j=np.argmin(q)
            if not q[j]<nr*(1-1e-3): return u,tr,'stall'
            u=u+C[:,j]
            if stop and i>=stop[0] and q[j]>stop[1]: return u,tr,'slow'
            try: w1,w2=s.lines(u[:-1],np.exp(u[-1]))
            except FloatingPointError: return u,tr,'nocone'
        return u,tr,'maxit'
def from_two(s,f):
    """central field as Fourier coefficients in tau from a solution of two.py"""
    from two import Two
    z=np.load(f); K=int(z['K']); u=z['u']; T=Two(K); H=u[-1]; N=T.Ev@u[T.iN]; Z=np.linalg.solve(T.DE/H-np.eye(T.nt),-2*N)
    lz=T.PE@np.log(Z); t=T.tau.copy(); Et=lambda t:np.c_[np.cos(np.outer(t,2*np.pi*np.arange(K))),np.sin(np.outer(t,2*np.pi*np.arange(1,K)))]; Ot=lambda t:np.c_[np.cos(np.outer(t,T.w)),np.sin(np.outer(t,T.w))]
    n=256; tau=np.arange(n)/n; t=tau.copy()
    for _ in range(400): t=t+.5*(tau-(t-Et(t)@lz/H))
    assert abs(tau-(t-Et(t)@lz/H)).max()<1e-9
    ph=Ot(t)@u[T.iA]; return np.r_[2/n*np.cos(np.outer(s.w,tau))@ph,2/n*np.sin(np.outer(s.w,tau))@ph],H,2/Z
if __name__=='__main__':
    import time
    np.set_printoptions(precision=4,suppress=True,linewidth=170)
    for f in ('thr_two','second_K48'):
        for K,nt in ((10,48),(16,96)):
            s=DN(K,nt); c,H,XC=from_two(s,'sol/%s.npz'%f); print(f,K,nt,'amp',np.hypot(c[:K],c[K:]),'XC',XC.min(),XC.max())
            try:
                t0=time.time(); w1,w2=s.lines(c,H); R,inf=s.res(np.r_[c,np.log(H)][:,None],w1,w2); print(w1,w2,'res',np.linalg.norm(R),inf[0]['am'],inf[0]['y1'],inf[0]['last'],inf[0]['y2'],'time',time.time()-t0)
                u,tr,st=s.newton(c,H,verb=True); print(st,time.time()-t0)
            except FloatingPointError as e: print(e)
