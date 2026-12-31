"""Interior from the central field in double null similarity coordinates (equations of ../third/dn.py), extended to
 alt=False: phi_c(tau+P)=phi_c(tau)+kap*P, all harmonics (no symmetry) and to the rate of K_c.
 alt=True : phi_c(tau+H)=-phi_c(tau), odd harmonics. T = H (alt) or P.
unknowns u=[cos(K),sin(K),kap,log T]; kap is held at 0 if alt.
res(): h on the line w1 minus the analytic series at C = non-analytic part. rate(): |v|dK_c/dv at the center, eq. (2.1) of REFLECT.md:
 rate(U)=int_0^inf dw [(th^2-2mu) g L/X^2](tau=U-w,w)."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS'): os.environ.setdefault(k,'1')
import numpy as np
np.seterr(all='ignore')
class G:
    def __init__(s,K,nt=48,alt=True,ym=.33,oC=18,o0=10,cfl=1.2,w0=.04,yc=3e-4):
        s.K,s.nt,s.alt,s.ym,s.oC,s.o0,s.cfl,s.w0,s.yc=K,nt,alt,ym,oC,o0,cfl,w0,yc; s.tau=np.arange(nt)/nt; s.n=2*K+2
        w=np.pi*np.arange(1,2*K,2) if alt else 2*np.pi*np.arange(1,K+1); s.w=w; s.Od=np.c_[np.cos(np.outer(s.tau,w)),np.sin(np.outer(s.tau,w))]
        k=np.fft.fftfreq(nt,1/nt); k2=k.copy(); k2[nt//2]=0; F=np.fft.fft(np.eye(nt),axis=0); s.k=k; fl=np.exp(-36*(np.abs(2*k)/nt)**16)
        s.DE=np.real(np.fft.ifft(2j*np.pi*k2[:,None]*F,axis=0)); Fe=np.real(np.fft.ifft(fl[:,None]*F,axis=0))
        if alt:
            e=np.exp(1j*np.pi*s.tau); Q=np.fft.fft(np.conj(e)[:,None]*np.eye(nt),axis=0); s.Dd=np.real(e[:,None]*np.fft.ifft(1j*np.pi*(2*k+1)[:,None]*Q,axis=0)); fl=np.exp(-36*(np.abs(2*k+1)/(nt+1))**16); Fd=np.real(e[:,None]*np.fft.ifft(fl[:,None]*Q,axis=0))
        else: s.Dd,Fd=s.DE,Fe
        s.F1=np.array([Fe,Fd,Fd,Fe,Fe])
    def center(s,A,T,kp):
        h=[A];ph=[A];g=[1+0*A];B=[1+0*A];th=[0*A];M=[0*A];qq=[]
        for k in range(s.o0):
            qq.append(sum((th[i]*th[k+1-i] for i in range(1,k+1)),0*A))
            r=(s.Dd@h[k])/T+(kp if k==0 else 0)+k*h[k]-sum((B[j]*(k-j+1)*h[k-j+1] for j in range(1,k+1)),0*A)-sum((M[i]*th[k+1-i] for i in range(1,k+1)),0*A)
            h.append(r/(k+1)); ph.append(h[-1]/(k+2)); th.append(h[-1]-ph[-1]); g.append(sum(g[j]*qq[k-j] for j in range(k+1))/(k+1)); B.append(g[-1]/(k+2)); M.append(g[-1]-B[-1])
        return h,ph,g,B
    def rhs(s,Y,T,kp):
        X,h,ph,g,b=Y; th=(h-ph)/X; M=(g-b)/X; L=(s.DE@X)/T-X+b; return np.array([L,(s.Dd@h)/T+kp-(g-b)*th,L*th,L*g*th*th*X,L*M])
    def dens(s,Y,T): X,h,ph,g,b=Y; L=(s.DE@X)/T-X+b; return ((h-ph)**2-2*(1-b/g))*g*L/X**2
    def march(s,U,ws,keep=False,rate=False):
        """U: (n,m) columns"""
        T=np.exp(U[-1]); kp=U[-2]; A=s.Od@U[:-2]; co=s.center(A,T,kp); p=lambda c,X:sum(z*X**i for i,z in enumerate(c)); X=0*A; n=8; dw=s.w0/n; f=lambda X:(s.DE@X)/T-X+p(co[3],X)
        for i in range(n): k1=f(X);k2=f(X+dw/2*k1);k3=f(X+dw/2*k2);k4=f(X+dw*k3);X=X+dw/6*(k1+2*k2+2*k3+k4)
        Y=np.array([X]+[p(z,X) for z in co]); w=s.w0; out=[]; hm=s.cfl*float(np.min(T))*(1 if s.alt else .5)/(np.pi*s.nt)
        if s.alt is False: hm*=2
        sh=lambda f,w:np.fft.fft(f,axis=0)*np.exp(-2j*np.pi*np.outer(s.k,w/T))
        if rate: f0=co[0][1] if False else co[0][1]; d0=sh(f0**2/12,0.); d1=sh(s.dens(Y,T),w); R=s.w0/2*(d0+d1)
        for w1 in ws:
            while w<w1-1e-12:
                d=min(hm,.25*w,w1-w); k1=s.rhs(Y,T,kp);k2=s.rhs(Y+d/2*k1,T,kp);k3=s.rhs(Y+d/2*k2,T,kp);k4=s.rhs(Y+d*k3,T,kp); Y=np.matmul(s.F1,Y+d/6*(k1+2*k2+2*k3+k4)); w+=d
                if rate: d0=d1; d1=sh(s.dens(Y,T),w); R=R+d/2*(d0+d1)
                if keep: out.append((w,Y.copy()))
            if not keep: out.append(Y.copy())
        if not rate: return out
        N=s.nt; Z=np.zeros((4*N,)+R.shape[1:],complex); Z[:N//2]=R[:N//2]; Z[-(N//2)+1:]=R[-(N//2)+1:]; return out,4*np.real(np.fft.ifft(Z,axis=0))   # rate on a 4 times finer grid, so that the constraint also holds between the nodes
    def cone(s,Y,T,kp):
        X,h,ph,g,b=Y; I=np.eye(s.nt); D=s.DE/T; L=D@X-X+b; m=(g-b)/X; d=np.linalg.solve(D-np.diag(1-m),-L); XC=X+d; e=d/X; F=ph+(h-ph)*e; bC=b+(g-b)*e; dt=bC/XC
        Do=(s.Dd/T)/dt[:,None]; De=D/dt[:,None]; dp=Do@F+kp/dt; N=np.linalg.solve(De-np.diag(1+dp**2),-np.ones(s.nt)); a=1/N-1; th0=np.linalg.solve(Do-np.diag(a),-dp)
        h=[F+th0];ph=[F];g=[1+a];B=[1+0*a];M=[a];th=[th0];W=a*th0;T2=[]; conv=lambda X,Y,k:sum(X[j]*Y[k-j] for j in range(k+1))
        for k in range(1,s.oC+1):
            T2.append(conv(th,th,k-1)); Q=sum(g[j]*T2[k-1-j] for j in range(k)); ph.append(((k-1)*ph[k-1]-th[k-1])/k); B.append(((k-1)*B[k-1]-M[k-1])/k); g.append(((k-1)*g[k-1]-Q)/k); M.append(g[k]-B[k])
            R=W+sum(M[j]*th[k-j] for j in range(1,k+1))-a*ph[k]-sum((B[j]*(k-j+1)*h[k-j+1] for j in range(2,k+1)),0*a)
            h.append(np.linalg.solve(Do-np.diag((k+1)*a-k),R)); th.append(h[k]-ph[k]); W=W+conv(M,th,k)
        return dict(XC=XC,F=F,a=a,am=(a*dt).mean(),h=h,dt=dt,mu=(g[0]-B[0])/g[0],dp=dp,th0=th0)
    def lines(s,u,wmax=60):
        L=s.march(u[:,None],[wmax],keep=True); w=np.array([q[0] for q in L]); X=np.array([q[1][0][:,0] for q in L]); y=(1-X/X[-1]).max(1)
        if not np.isfinite(y).all() or X.max()>1e6: raise FloatingPointError('no cone')
        j=np.argmax(y<=s.yc) or len(y)-1; q=s.cone(L[j][1][...,0],np.exp(u[-1]),u[-2])   # matching depth inside the disk of convergence (a singularity outside C can be close)
        hk=max(np.abs(q['h'][-1]).max(),np.abs(q['h'][-2]).max()**(s.oC/(s.oC-1)),1e-30); s.ymc=min(s.ym,(1e-7/hk)**(1/s.oC)); i=np.argmax(y<=s.ymc); return w[i],w[j]
    def res(s,U,w1,w2,rate=False):
        o=s.march(U,[w1,w2],rate=rate); (Y1,Y2),Rt=o if rate else (o,None); n=U.shape[1]; R=np.full((s.nt,n),np.nan); inf=[None]*n; T=np.exp(U[-1])
        for i in range(n):
            if not np.isfinite(Y2[...,i]).all(): continue
            try: q=s.cone(Y2[...,i],T[i],U[-2,i])
            except np.linalg.LinAlgError: continue
            y=1-Y1[0,:,i]/q['XC']; S=sum(z*y**k for k,z in enumerate(q['h'])); R[:,i]=Y1[1,:,i]-S; q['y1']=(y.min(),y.max()); q['last']=np.abs(q['h'][-1]*y**s.oC).max(); inf[i]=q
        return R/np.sqrt(s.nt),inf,Rt
    def size(s,u):   # rms of dphi_c/dtau
        T=np.exp(u[-1]); c=u[:-2]*np.r_[s.w,s.w]/T; return np.sqrt((c**2).sum()/2+u[-2]**2)
    def osc(s,u): T=np.exp(u[-1]); return float(np.sqrt(((u[:-2]*np.r_[s.w,s.w]/T)**2).sum()/2))
    def den(s,u): q=max(np.linalg.norm(u[:-2])/2**.5,1e-12); return q/(1+q)   # so that neither zero nor very large fields reduce the normalised residual
    def info(s,u):
        w1,w2=s.lines(u); R,inf,rt=s.res(u[:,None],w1,w2,True); q=inf[0]; am=q['am']; e=am/(1-am); r=np.linalg.norm(R[:,0]); rt=rt[:,0]
        return dict(r=r,P=float(np.exp(u[-1])*(2 if s.alt else 1)),am=float(am),kap=float(u[-2]),rmin=float(rt.min()),rmean=float(rt.mean()),rmax=float(rt.max()),c=float(r/s.ymc**e/s.den(u)),size=float(s.size(u)),osc=float(np.linalg.norm(u[:-2])),mx=float(q['last']),amin=float(q['a'].min()),amax=float(q['a'].max()),rt=rt,ym=float(s.ymc))
    def newton(s,u,it=25,free=None,pen=0.,tol=1e-9,maxstep=.5,eps=1e-6,verb=False,dl=0.,norm=False):
        """free: mask of free unknowns. pen: weight of the penalty on min(rate)<dl. norm: minimise the normalised singular part (for floors)"""
        fr=np.ones(s.n,bool) if free is None else free.copy(); fr[-2]&=not s.alt; I=np.eye(s.n)[:,fr]; tr=[]; w1,w2=s.lines(u); st='maxit'
        def vec(U):
            R,inf,rt=s.res(U,w1,w2,pen>0)
            if norm:
                for i,q in enumerate(inf):
                    if q: am=min(q['am'],.98); R[:,i]=R[:,i]/s.ymc**(am/(1-am))/s.den(U[:,i])
            return (np.vstack([R,pen*np.maximum(0,dl-rt)/np.sqrt(4*s.nt)]) if pen else R),inf
        for i in range(it):
            R,inf=vec(u[:,None]+np.c_[np.zeros(s.n),eps*I])
            if not np.isfinite(R).all(): return u,tr,'nan'
            r=R[:,0]; J=(R[:,1:]-r[:,None])/eps; nr=np.linalg.norm(r); T=np.r_[u[s.K:2*s.K]*s.w,-u[:s.K]*s.w,0,0][fr]; T=T/max(np.linalg.norm(T),1e-9); Us,S_,V_=np.linalg.svd(np.vstack([J,T]),full_matrices=False); g=Us.T@np.r_[r,0]
            tr.append((float(nr),float(np.exp(u[-1])*(2 if s.alt else 1)),float(inf[0]['am']),float(u[-2]),float(S_[-1])))
            if verb: print('  %2d r %.2e P %.5f a %.5f k %.4f sv %.1e'%(i,*tr[-1]),flush=True)
            if nr<tol: return u,tr,'ok'
            C=[]
            for mu in S_[0]*np.r_[0,1e-6,1e-5,1e-4,1e-3,1e-2,1e-1]:
                d=-V_.T@(g*S_/(S_**2+mu**2)); C+=[d*min(1,maxstep/np.linalg.norm(d))*q for q in (1,.3,.1)]
            C=I@np.array(C).T; Q,_=vec(u[:,None]+C); q=np.where(np.isfinite(Q).all(0),np.linalg.norm(np.nan_to_num(Q),axis=0),np.inf); j=np.argmin(q)
            if not q[j]<nr*(1-(1e-2 if norm or pen else 1e-3)): return u,tr,'stall'
            u=u+C[:,j]
            if norm and s.osc(u)>12: return u,tr,'large'
            try: w1,w2=s.lines(u)
            except FloatingPointError: return u,tr,'nocone'
        return u,tr,st
def pad(u,K):
    k=(len(u)-2)//2; m=min(k,K); w=np.zeros(2*K+2); w[:m]=u[:m]; w[K:K+m]=u[k:k+m]; w[-2:]=u[-2:]; return w
def tone(s,A,om,kp=0.):
    u=np.zeros(s.n); u[0]=A; u[-2]=kp; u[-1]=np.log((np.pi if s.alt else 2*np.pi)/om); return u
if __name__=='__main__':
    import time
    # 1 rate against reflect/tone2.log: A=1 om=1: 0.0425 0.2307 0.419 ; A=1.2 om=.6: .0344 .1845 .334
    for alt in (True,False):
        s=G(8,48,alt)
        for A,om in ((1,1),(1.2,.6),(1.,1.4)): t=time.time(); q=s.info(tone(s,A,om)); q.pop('rt'); print(alt,A,om,{k:round(v,5) for k,v in q.items()},'%.1fs'%(time.time()-t),flush=True)
        if not alt:
            for k2 in (.2,.3,1/3,.36,.45,.57613,.65): q=s.info(tone(s,0,2.,k2**.5)); q.pop('rt'); print('CSS',k2,{k:round(v,7) for k,v in q.items()},flush=True)
