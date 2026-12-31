"""Overdetermined (least squares) solver for alternating echoing interiors: h = polynomial of low degree in x times odd Fourier sum, residual of the field equation on a finer grid.
A rough part (1-x)^e at the cone cannot be represented and leaves a residual, so only solutions that are smooth at C give a residual that decreases to zero under refinement."""
import sys,os; E=os.path.abspath('../examples'); sys.path.insert(0,E); sys.dont_write_bytecode=True
import warnings; warnings.filterwarnings('ignore')
from dss import *; from scipy.interpolate import CubicSpline; from multiprocessing import get_context; import json
def Tmat(nc,nf):
    """odd harmonics 2k+1 < 2 nc from nc nodes on the half period to nf nodes"""
    f=np.r_[np.eye(nc),-np.eye(nc)]; c=np.fft.fft(f,axis=0)/(2*nc); k=np.fft.fftfreq(2*nc,1/(2*nc)); c[abs(k)==nc]=0; s=np.arange(nf)/(2*nf); return np.real(np.exp(2j*np.pi*np.outer(s,k))@c)
class GN:
    def __init__(s,ntc,nxc,ntf=None,nxf=None):
        s.c=Prob(ntc,nxc); s.f=Prob(ntf or int(1.4*ntc),nxf or int(1.7*nxc)); s.T=Tmat(ntc,s.f.nt); s.X=s.c.o.ev(s.f.o.x); s.DT=s.f.Dt@s.T; s.w=np.full(s.f.nx,s.f.nx**-.5) if hasattr(s.f,"nx") else 1.; s.n=ntc*nxc
    def F(s,u,jac=False):
        h=u[:s.n].reshape(s.c.nt,s.c.nx); om=u[s.n]; hf=s.T@h@s.X.T; ht=s.DT@h@s.X.T; r=rhs(s.f.o,hf,jac); f=r[0] if jac else r; sc=s.w/np.sqrt(s.f.nt); R=((om*ht-f)*sc).ravel()
        if not jac: return R
        LX=r[1]@s.X; A=om*s.DT[:,None,:,None]*s.X[None,:,None,:]-s.T[:,None,:,None]*LX[:,:,None,:]; A=(A*sc[None,:,None,None]).reshape(len(R),s.n)
        ph=(s.c.Dt@h).ravel(); ph=ph/np.linalg.norm(ph); return R,np.c_[A,(ht*sc).ravel()],ph
    def solve(s,u,it=40,verb=True,tol=1e-12):
        u=u.copy(); r=np.linalg.norm(s.F(u)); mu=1e-3
        for i in range(it):
            R,J,ph=s.F(u,True); m=J.shape[1]; G=J.T@J; g=J.T@R; G+=np.outer(np.r_[ph,0],np.r_[ph,0])*np.trace(G)/m; ok=False
            for _ in range(12):
                d=-np.linalg.solve(G+mu*mu*np.eye(m),g); v=u+d
                with np.errstate(all='ignore'): rv=np.linalg.norm(s.F(v))
                if rv<r: ok=True; break
                mu*=4
            if not ok: break
            dr=r-rv; u,r=v,rv; mu=max(mu/8,1e-9)
            if verb and i%5==0: print('   it %d res %.3e P %.5f mu %.0e'%(i,r,1/u[s.n],mu),flush=True)
            if dr<1e-3*r and mu<1e-8: break
        return u,r
    def start(s,S,x,t0,hp): t=np.arange(s.c.nt)/s.c.nt; Y=S(t0+t*hp)-(S(t0)+S(t0+hp))/2; return s.c.pack(CubicSpline(x,Y.T)(s.c.o.x).T,.5/hp)
def J(a):
    t0,hp,nt,nx=a; g=GN(nt,nx); u=g.start(S,z['x'],t0,hp); r0=np.linalg.norm(g.F(u)); u,r=g.solve(u,verb=False); i=info(g.c,u); return a,r0,r,i,u
if __name__=='__main__':
    # check on the threshold solution
    p=Prob(64,96); th=np.load(E+'/sol/threshold.npz')['u']
    for n in ((16,24),(24,32),(32,40)): g=GN(*n); u,r=g.solve(resample(p,th,g.c)*np.r_[np.full(g.n,1.05),1.02],verb=False); print('threshold',n,'res %.2e P %.6f a %.6f'%(r,1/u[g.n],info(g.c,u)['a']),flush=True)
    z=dict(np.load('field.npz')); S=CubicSpline(z['t'],z['Y']); nt,nx=int(sys.argv[1]),int(sys.argv[2]); B=[]
    with get_context('fork').Pool(4) as P:
        for a,r0,r,i,u in P.imap(J,[(t0,hp,nt,nx) for t0 in (.3,1.3,2.5) for hp in (3.7,3.85)]): print('t0 %.1f H %.2f'%a[:2],'res0 %.2e res %.3e'%(r0,r),{k:round(float(x),5) for k,x in i.items()},flush=True); B.append((r,u))
    np.savez('gn_%d_%d.npz'%(nt,nx),nt=nt,nx=nx,u=np.array([b[1] for b in B]),r=[b[0] for b in B])
