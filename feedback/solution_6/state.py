"""Backgrounds from the double-double states of cone_long_period/st (read only) on a finer element grid. Magnus steps (4th order, 2 Gauss points), one Jacobian in memory at a time.
Interface of cone_uniform (attributes s, H, n, rc, ph, map, ix, J, Nop, w, sg), so the functions of core_reflection can be used without a change."""
import os,sys,hashlib; os.environ.setdefault('OMP_NUM_THREADS','3'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','3'); sys.dont_write_bytecode=True
import numpy as np; from scipy.linalg import expm; from scipy.integrate import cumulative_trapezoid as ct
D=os.path.dirname(os.path.abspath(__file__)); F=D+'/..'; sys.path[:0]=[D,F+'/ladder']; import solver,full
g3=np.sqrt(3)/6
class BGs: pass
PT=os.environ.get('PERT','')      # 'delta,j,w': adds delta*cos(pi*q*sig)*sin(w x)/w to h, q=2j+1 (sign change after H) or 2j; sup|d_x| = |delta|
def pert(c,at):
    if not PT: return at
    d,j,w=(float(v) for v in PT.split(',')); q=2*j+(c.sg0<0); X=c.s.x; return lambda sig:at(sig)+d*np.cos(np.pi*q*np.asarray(sig))[:,None]*np.sin(w*X)/w
class St:
    def __init__(c,nm,n=600,ne=None,k=14,eps=None):
        p0=next(p for p in (D+'/st/',F+'/cone_long_period/st/') if os.path.exists(p+nm+'.npz')); s0,h0,H=solver.load(p0+nm); z=np.load(p0+nm+'.npz'); c.key=nm; c.sg0=float(z['sg']); c.c0=float(z['c0']) if 'c0' in z.files and np.isfinite(z['c0']) else 0.
        s=c.s=BGs(); eps=eps or s0.eps; ne=ne or s0.ne; s.o=o=full.S(9,ne,k,eps,X1=1.); s.x=o.x; s.nx=o.nx; s.H=c.H=H; s.m=c.n=n; s.ts=np.linspace(0,H,n+1); Ev=s0.o.ev(np.minimum(o.x,1.)); c.at=lambda sig:s0.at(h0,sig)@Ev.T
        c.at=pert(c,c.at); s.hs=np.vstack([c.at(np.arange(n)/n),c.at(np.array([1.]))]); s.f=o.rhs(s.hs); s.th,s.G,s.B=o.fields(s.hs); s.Th=np.eye(s.nx)-o.A; s.mean=o.A[-1]; s.a=s.G[:,-1]-1; s.kap=np.trapezoid(s.a,s.ts)/H; s.z=-s.f@s.mean; s.Gam=lambda i:o.I@((2*s.th[i]*o.xi)[:,None]*s.Th)
        b=2*s.B[:,0]*np.exp(-s.ts); I=ct(b,s.ts,initial=0); tot=I[-1]/(1-np.exp(-H)); c.rc=(tot-I)*np.exp(s.ts)/2; c.i0=int(np.argmin(c.rc[:-1])); c.J=o.A; c.ix=np.arange(1,s.nx); c.X=o.x[1:]; c.tag='%s_%d_%d_%d_%g'%(nm,n,ne,k,eps)+PT.replace(',','_'); c.w=None; c.Q={}
    def ph(c,d): return int(round(c.i0+d/c.H*c.n))%c.n
    def step(c,i):
        s=c.s; dt=c.H/c.n; h=c.at((i+np.array([.5-g3,.5+g3]))/c.n); a=s.o.rhs(h[:1],True)[1][0]; b=s.o.rhs(h[1:],True)[1][0]; return expm(dt/2*(a+b)+np.sqrt(3)/12*dt*dt*(b@a-a@b))
    def seg(c,i,j):                                       # evolution from step i to step j>i (indices may exceed n: the linear operator has period H up to sign, which does not matter); cached
        f=D+'/data/seg_%s_%d_%d.npy'%(c.tag,i,j)
        if os.path.exists(f): return np.load(f)
        Q=np.eye(c.s.nx)
        for q in range(i,j): Q=c.step(q%c.n)@Q
        np.save(f+'.tmp.npy',Q); os.replace(f+'.tmp.npy',f); return Q
    def prep(c,ii):                                       # full maps from the steps ii, by products of segments
        ii=sorted(set(ii)); S=[c.seg(a,b) for a,b in zip(ii,ii[1:]+[ii[0]+c.n])]
        for k,i in enumerate(ii):
            Q=np.eye(c.s.nx)
            for r in range(len(ii)): Q=S[(k+r)%len(ii)]@Q
            if c.w is None: w=np.linalg.eigvals(Q); c.w=w[np.argsort(-abs(w))]; c.sg=np.sign(c.w[0].real)
            c.Q[i]=c.sg*Q/abs(c.w[0])
        return c
    def map(c,i,k=1): 
        if i not in c.Q: c.prep([i])
        return np.linalg.matrix_power(c.Q[i],k)
    def Rm(c,i): G=c.s.Gam(i); return G-(c.s.o.A@(c.s.G[i][:,None]*G))/c.s.B[i][:,None]
    def setN(c,i): s=c.s; e=np.sign(s.th[i][-1]); c.Nop=e*(2*s.th[i][:,None]*s.Th-(s.G[i]/s.B[i]-1)[:,None]*c.Rm(i))
    def shift(c,i): return c.s.f[i]+c.s.x*(c.s.o.D@c.s.hs[i])
GR=dict(s2A=(300,24,12,.025),s3A=(380,28,12,.015),s4A=(560,34,12,.012),d32A=(500,24,12,.03),d51A=(300,24,12,.05),d61A=(300,24,12,.05),s2B=(400,34,14,.02),s3B=(500,36,14,.01),s4B=(700,40,14,.008),d32B=(400,34,14,.03),d51B=(400,34,14,.04),d61B=(400,34,14,.04))
def get(nm,**k): n,ne,kk,eps=GR[nm]; return St(nm,**dict(dict(n=n,ne=ne,k=kk,eps=eps),**k))
GR.update(s3D=(500,36,14,.01),s4D=(700,40,14,.008),s5C=(1000,52,14,.003),s5D=(1000,52,14,.003),s6C=(1200,58,14,.001),s7A=(1400,66,14,.00035),b7=(1400,66,14,.00035))
GR.update(s6A=(1200,58,14,.001),s6B=(1200,58,14,.001),c6=(1200,58,14,.001),t6c=(1200,58,14,.001),t6s=(1200,58,14,.001),y7=(1400,66,14,.00035))   # solutions 6 and 7: approximate
if __name__=='__main__':
    c=get(sys.argv[1]); i=c.ph(.65); c.map(i); l=np.log(c.X); print(sys.argv[1],'nx',c.s.nx,'H %.5f rc %.5f'%(c.H,c.rc[i]),'max node spacing in log x for x>.2 rc: %.4f'%np.diff(l)[c.X[1:]>.2*c.rc[i]].max(),'rates',np.log(abs(c.w[:5]))/c.H,'sg',c.sg,'sg0',c.sg0,'1-kap %.4f'%(1-c.s.kap),flush=True)
