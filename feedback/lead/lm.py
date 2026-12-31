"""Levenberg-Marquardt, overdetermined, extended domain 0<=x<=XL: h = polynomial (nxc nodes) times odd Fourier sum (ntc nodes on P/2); residual on a finer grid. mode 'thr' = check on the threshold solution; else guess file."""
import sys; from gn import Tmat; import ext as X, numpy as np; from multiprocessing import get_context
class LM:
    def __init__(s,ntc,nxc,XL,ntf=None,nxf=None):
        s.c=X.PE(ntc,nxc,XL); s.f=X.PE(ntf or int(1.35*ntc),nxf or int(1.4*nxc),XL); s.T=Tmat(ntc,s.f.nt); s.X=s.c.o.ev(s.f.o.x); s.DT=s.f.Dt@s.T; s.n=ntc*nxc; s.sc=1/np.sqrt(s.f.n)
    def F(s,u,jac=False):
        h=u[:s.n].reshape(s.c.nt,s.c.nx); om=u[s.n]; hf=s.T@h@s.X.T; ht=s.DT@h@s.X.T; r=X.rhs(s.f.o,hf,jac); f=r[0] if jac else r; R=((om*ht-f)*s.sc).ravel()
        if not jac: return R
        LX=r[1]@s.X; A=om*s.DT[:,None,:,None]*s.X[None,:,None,:]-s.T[:,None,:,None]*LX[:,:,None,:]; ph=(s.c.Dt@h).ravel(); return R,np.c_[A.reshape(len(R),s.n)*s.sc,ht.ravel()*s.sc],ph/np.linalg.norm(ph)
    def solve(s,u,it=60,verb=False,mu=1e-2):
        r=np.linalg.norm(s.F(u)); H=[(r,1/u[s.n])]; D=np.r_[np.full(s.n,1/np.sqrt(s.n)),3.]
        for i in range(it):
            R,J,ph=s.F(u,True); Js=J/D; G=Js.T@Js; g=Js.T@R; p=np.r_[ph/D[:-1],0]; p/=np.linalg.norm(p); G+=np.outer(p,p)*100; ok=False
            for _ in range(14):
                d=-np.linalg.solve(G+mu*mu*np.eye(len(g)),g)/D
                with np.errstate(all='ignore'): v=u+d; rv=np.linalg.norm(s.F(v))
                if rv<r: ok=True; break
                mu*=3
            if not ok: break
            if verb: print('   it %d res %.3e P %.5f mu %.0e'%(i,rv,1/v[s.n],mu),flush=True)
            dr=r-rv; u,r=v,rv; mu=max(mu/4,1e-10); H.append((r,1/u[s.n]))
            if dr<2e-3*r and mu<1e-6: break
        return u,r,H
if __name__=='__main__':
    XL=float(sys.argv[2])
    if sys.argv[1]=='thr':
        from dss import Prob; import dss; z=np.load(X.E+'/sol/threshold.npz'); p=Prob(64,96)
        def guess(q,fac):
            H=dss.resample(p,z['u'],Prob(q.nt,96))[:-1].reshape(q.nt,96); xx=q.o.x; m=xx<=1; Y=np.zeros((q.nt,q.nx)); Y[:,m]=H@p.o.ev(xx[m]).T; Y[:,~m]=H[:,-1:]+(H@p.o.D[-1])[:,None]*(xx[~m]-1); return np.r_[Y.ravel()*fac,z['u'][-1]*fac]
        for n in ((16,24),(24,32)):
            for fac in (1.,.9,1.1): g=LM(*n,XL); u,r,H=g.solve(guess(g.c,fac)); print(n,fac,'its',len(H),'res %.2e -> %.2e'%(H[0][0],r),X.fm(X.info(g.c,u)),flush=True)
    else:
        sys.argv=['x',sys.argv[1],XL]+sys.argv[3:]; import newF
        K=float(sys.argv[3]); G=[tuple(map(int,s.split(':'))) for s in sys.argv[4:]]
        def JJ(t0):
            u=None;o=[]
            for n in G:
                g=LM(*n,XL); w=newF.G(g.c,t0,3.85,K) if u is None else X.resample(p,u,g.c); u,r,H=g.solve(w); p=g.c; o.append('%s its %d res %.2e -> %.2e P %s  %s'%(n,len(H),H[0][0],r,['%.3f'%h[1] for h in H[::max(1,len(H)//6)]],X.fm(X.info(g.c,u))))
            return t0,o,u,n
        with get_context('fork').Pool(4) as P:
            for t0,o,u,n in P.imap(JJ,(.1,.8,1.5,2.2)): print('t0',t0,*o,sep='\n   ',flush=True); np.savez('lm_%.2f_%.1f_%d.npz'%(XL,t0,n[0]),u=u,nt=n[0],nx=n[1],XL=XL)
