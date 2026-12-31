"""Exact linearized operator L[h(t,.)] (transport, regular center, averages, finite propagation, all present) on loops h(t+H)=-h(t) that do NOT solve the field equation.
part 1: h = s * (solution 1): leading rate as a function of the amplitude s.
part 2: loops that satisfy the two laws on C (a'=(1+a)(a-zeta^2), theta'=a theta+zeta, hence kappa=<zeta^2>) with small residual, searched for a small leading rate. Result stored in data/loop.npz (resumes from it).
usage: loops.py 1 | 2 [target rate] | 3 (fine check of the stored loop)"""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','4'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','4'); sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+'/../ladder']
import numpy as np, full; from scipy.optimize import least_squares
u=np.load(D+'/../r1_cert/sol_s1_48_64.npz')['u']; nt,nx0=48,64; H=.5/u[-1]; hb=u[:-1].reshape(nt,nx0); Ch=np.polynomial.chebyshev
x0=(1-np.cos(np.pi*np.arange(nx0)/(nx0-1)))/2; Cx=np.linalg.solve(Ch.chebvander(2*x0-1,nx0-1),hb.T).T; cf=np.fft.fft(np.r_[Cx,-Cx],axis=0)/(2*nt); kf=np.fft.fftfreq(2*nt,1/(2*nt)); cf[abs(kf)==nt]=0
class Grid:
    def __init__(s,ne,k,n):
        s.o=o=full.S(9,ne,k,.3,X1=1.); s.n=n; s.tm=(np.arange(n)+.5)/n; s.h0=np.real(np.exp(1j*np.pi*np.outer(s.tm,kf))@cf)@Ch.chebvander(2*o.x-1,nx0-1).T
        # time derivative on the antiperiodic midpoint grid (spectral)
        q=np.fft.fftfreq(2*n,1/(2*n)); q[abs(q)==n]=0; s.q=1j*q*np.pi/H
    def dt(s,f,sg): F=np.r_[f,sg*f]; return np.real(np.fft.ifft(s.q[:,None]*np.fft.fft(F.reshape(2*s.n,-1),axis=0),axis=0))[:s.n].reshape(f.shape)
    def basis(s,p,nm,nk):
        c=p.reshape(nm,2,nk); j=2*np.arange(nm)+1; T=np.stack([np.cos(np.pi*np.outer(s.tm,j)),np.sin(np.pi*np.outer(s.tm,j))],2); X=np.stack([Ch.chebval(2*s.o.x-1,np.eye(nk+1)[i+1]) for i in range(nk)]); return np.einsum('tmc,mck,kx->tx',T,c,X)
    def laws(s,h):
        th,G,B=s.o.fields(h); a=G[:,-1]-1; t=th[:,-1]; z=-(B*th*s.o.xi)@(s.o.A[-1]) ; return s.dt(a[:,None],1)[:,0]-(1+a)*(a-z*z),s.dt(t[:,None],-1)[:,0]-a*t-z,a,z,t
    def rates(s,h,k=4,pw=0):
        J=s.o.rhs(h,True)[1]; e=H/s.n/2; I=np.eye(s.o.nx); W=np.linalg.solve(I-e*J,I+e*J); M=I
        for w in W: M=w@M
        Q=M[1:,1:]-M[:1,1:]
        if pw: P=np.linalg.matrix_power(Q/20,pw); return (np.log(np.linalg.norm(P))/pw+np.log(20))/H
        r=np.linalg.eigvals(Q); r=r[np.argsort(-abs(r))][:k]; return np.log(abs(r))/H,r     # constants removed
if __name__=='__main__':
    m=sys.argv[1]
    if m=='1':
        for g in (Grid(3,16,200),Grid(4,18,400)):
            for s in (.1,.3,.5,.6,.7,.8,.9,1.):
                h=s*g.h0; r1,r2,a,z,t=g.laws(h); print('nx %d n %d amplitude %.1f: leading rates %s | kappa=<a> %.4f <zeta^2> %.4f | residuals of the laws on C %.1e %.1e | theta_C in [%.2f,%.2f]'%(g.o.nx,g.n,s,np.round(g.rates(h)[0],3),a.mean(),(z*z).mean(),abs(r1).max(),abs(r2).max(),t.min(),t.max()),flush=True)
    else:
        nm,nk=6,12; f=D+'/data/loop.npz'; p=np.load(f)['p'] if os.path.exists(f) else np.zeros(nm*2*nk)
        if m=='2':
            tg=float(sys.argv[2]); g=Grid(3,12,72)
            def F(p):
                h=g.h0+g.basis(p,nm,nk); r1,r2,*_=g.laws(h); r=g.rates(h,pw=4); return np.r_[10*r1,10*r2,3*max(r-tg,0),3e-3*p]   # log|M^4|/(4H): smooth upper bound of the rate
            for c in range(int(sys.argv[3])):
                r=least_squares(F,p,max_nfev=10,x_scale='jac' if c==0 else 1.,method='trf'); p=r.x+(0 if r.nfev>2 else 1e-4*np.random.default_rng(c).normal(size=len(p))); np.savez(f+'.tmp.npz',p=p); os.replace(f+'.tmp.npz',f); y=F(p); print('round',c,'cost %.3e'%r.cost,'laws %.1e'%(abs(y[:2*g.n]).max()/10),'rates',np.round(g.rates(g.h0+g.basis(p,nm,nk),4)[0],3),'|p|',np.round(np.linalg.norm(p),2),flush=True)
        for g in (Grid(3,16,144),Grid(4,18,400)):
            h=g.h0+g.basis(p,nm,nk); r1,r2,a,z,t=g.laws(h); fr=np.linalg.norm(g.dt(h,-1)-g.o.rhs(h)-(g.dt(h,-1)-g.o.rhs(h))[:,:1])/np.linalg.norm(g.o.rhs(h)); th,G,B=g.o.fields(h)
            print('CHECK nx %d n %d rates %s mult %s | kappa %.4f <zeta^2> %.4f laws on C %.1e %.1e | a_C in [%.3f,%.3f] theta_C in [%.2f,%.2f] | relative residual of the field equation inside %.2f | int theta^2dx/x %.2f..%.2f max a %.2f'%(g.o.nx,g.n,np.round(g.rates(h)[0],3),np.round(g.rates(h)[1][:2],2),a.mean(),(z*z).mean(),abs(r1).max(),abs(r2).max(),a.min(),a.max(),t.min(),t.max(),fr,((th**2*g.o.xi)@g.o.I[-1]).min(),((th**2*g.o.xi)@g.o.I[-1]).max(),(G/B-1).max()),flush=True)
