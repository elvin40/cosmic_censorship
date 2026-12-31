"""item 4: the EXAMPLES global solver (dss.py, unchanged) from (a) lead/sol/second_echoing.npz, (b) the field of field.py (one reference ray, better antiperiodicity). Also the residual of the evolved field in the equations of dss.py."""
import os,sys; sys.dont_write_bytecode=True; os.environ['OMP_NUM_THREADS']='6'; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'ex')
import numpy as np, dss, time; from scipy.interpolate import CubicSpline
C=np.polynomial.chebyshev
def fromlead(nt,nx):
    z=np.load('../lead/sol/second_echoing.npz'); x=z['x']; h=z['h']; o=dss.X(nx); c=C.chebfit(2*x/1.25-1,h.T,40); H=C.chebval(2*o.x/1.25-1,c); return tim(H,nt,3.85)
def tim(H,nt,hp):                                  # H(t uniform on half period, x) -> nt nodes by odd harmonics
    n=len(H); f=np.r_[H,-H]; c=np.fft.fft(f,axis=0)/(2*n); m=2*nt; G=np.zeros((m,H.shape[1]),complex); K=min(n,nt)-1; G[:K+1]=c[:K+1];G[-K:]=c[-K:]; return np.r_[np.real(np.fft.ifft(G,axis=0)*m)[:nt].ravel(),1/(2*hp)]
def mine(nt,nx,t0=10.5,N=3000,deg=36):
    z=np.load('field_%d.npz'%N); x=z['x'];I=x<=1.0001;T=z['T3'];t=z['t3'];m=(T>10.4)&(T<16); S=CubicSpline(t[m],C.chebfit(2*x[I]-1,z['Y3'][m][:,I].T,deg).T); a=CubicSpline(T,t)(t0); hp=3.838; s=a+np.arange(256)/256*hp; co=S(s); c0=S(a)[0]+S(a+hp)[0]; co=co.copy(); co[:,0]-=c0/2
    b=-(S(a+hp+np.arange(20)/256*hp)); b[:,0]+=c0/2; w=np.linspace(0,1,20)[:,None]; co[:20]=w*co[:20]+(1-w)*b                 # blend at the seam
    o=dss.X(nx); return tim(C.chebval(2*o.x-1,co.T),nt,hp)
if __name__=='__main__':
    for nm,g in (('lead file',fromlead),('field.py',mine)):
        for nt,nx in ((32,40),(48,40),(48,56),(64,56)):
            p=dss.Prob(nt,nx); u=g(nt,nx); R=p.F(u).reshape(nt,nx); ht=(p.Dt@u[:p.n].reshape(nt,nx))*u[p.n]; i=dss.info(p,u); t=time.time()
            v,r,ok=p.newton(u,tol=1e-9,it=30,stall=25); j=dss.info(p,v)
            print(nm,(nt,nx),'start: rms residual %.2e (rms h_t %.2f) P %.4f a %.4f mu %.4f tails %.0e %.0e'%(np.sqrt(np.mean(R**2)),np.sqrt(np.mean(ht**2)),i['P'],i['a'],i['mu'],i['tail_t'],i['tail_x']),'-> converged',ok,'res %.1e'%r,'P %.5f a %.5f mu %.4f tails %.0e %.0e'%(j['P'],j['a'],j['mu'],j['tail_t'],j['tail_x']),'moved rms %.3f'%np.sqrt(np.mean((v[:p.n]-u[:p.n])**2)),'%.0fs'%(time.time()-t),flush=True)
            if ok:
                w,l=dss.floquet(p,v); print('    multipliers',np.round(w[:7],3),'rates',np.round(l[:7],3)); np.savez('dss_%s_%d_%d.npz'%(nm[:4],nt,nx),u=v,nt=nt,nx=nx)
