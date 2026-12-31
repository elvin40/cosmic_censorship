"""Spectrum of a field chi normal to the background field Phi of an echoing solution (spherical background, Ric=2 dPhi dPhi, Phi(t+P/2)=-Phi):
   box chi = -k (dPhi)^2 chi,  angular number l,  k = curvature of the target (k=0: second independent scalar field).
x=r/r_C, t=-log r_C. chi=x^l Y, (x chi)_x = x^l w, Y=A_{l+1}w/(l+1):
 w_t=(gb/g1-x)w_x - l w + (1/g1)[ l gb (w-Aw)/x + (g-gb)/x (w-Y-l Aw) ] + k x Y[ (gb/g1)Phi_x^2 - (Phi_t+x Phi_x)Phi_x ]
Polynomials in x on [0,1] (smooth at center and at C). Exact controls: chi=1, Phi (k=0), cosh, sinh(sqrt(-k)Phi) have multiplier +1,-1 over half a period."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','2'); sys.dont_write_bytecode=True
D0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D0+'/../third']
import numpy as np, dss
from scipy.linalg import expm
class BG:
    def __init__(s,h,x,P): s.P=P; f=np.r_[h,-h]; s.n=len(f); s.c=np.fft.fft(f,axis=0)/s.n; s.kk=np.fft.fftfreq(s.n,1/s.n); s.x=x
    def on(s,o,ev):  s.co=s.c@ev(o.x).T; return s
    def h(s,t): return np.real(np.exp(2j*np.pi/s.P*np.outer(np.atleast_1d(t),s.kk))@s.co)
class Op:
    def __init__(s,nx,l): s.o=o=dss.X(nx); s.l=l; s.Al=o.A(l+1.); s.Bl=o.D@s.Al/(l+1); s.A1=o.A(1.)
    def L(s,h,k):
        """h (m,nx) -> (m,nx,nx)"""
        o,l,x=s.o,s.l,s.o.x; b,g,gb=dss.geo(o,h); g1=gb[:,-1:]; ht=dss.rhs(o,h); pt=ht@s.A1.T; px=b; m=g@o.B2.T; I=np.eye(o.nx)
        W=k*x*((gb/g1)*px**2-(pt+x*px)*px)
        return (gb/g1-x)[:,:,None]*o.D-l*I+(l*gb/g1)[:,:,None]*s.Bl+(m/g1)[:,:,None]*(I-(1/(l+1)+l)*s.Al)+W[:,:,None]*s.Al/(l+1)
def flow(op,bg,k,m,T=None,t0=0.,full=False):
    T=bg.P/2 if T is None else T; dt=T/m; r=np.sqrt(3)/6; M=np.eye(op.o.nx); out=[M]
    for i in range(m):
        L=op.L(bg.h(t0+(i+.5+np.array([-r,r]))*dt),k) if np.isscalar(k) else None; M=expm(dt/2*(L[0]+L[1])+np.sqrt(3)/12*dt*dt*(L[1]@L[0]-L[0]@L[1]))@M; out.append(M) if full else None
    return out if full else M
def load(name):
    if name=='1':
        z=np.load(D0+'/../examples/sol/threshold.npz'); h=z['u'][:-1].reshape(64,96); P=1/z['u'][-1]; o=dss.X(96); return h,z['x'],P,o.ev
    z=np.load(D0+'/bg%s.npz'%name); o=dss.X(len(z['x'])); return z['h'],z['x'],float(z['P']),o.ev
def spec(M,T): w=np.linalg.eigvals(M); w=w[np.argsort(-abs(w))]; return w,np.log(abs(w))/T
if __name__=='__main__':
    name=sys.argv[1]; ls=[int(a) for a in sys.argv[2].split(',')]; ks=[float(a) for a in sys.argv[3].split(',')]; gr=[tuple(map(int,a.split('x'))) for a in sys.argv[4].split(',')]
    h,x,P,ev=load(name); print('background',name,'P %.8f'%P,'node check %.1e'%abs(ev(x)-np.eye(len(x))).max(),flush=True)
    for l in ls:
        ops={g[0]:Op(g[0],l) for g in gr}
        for k in ks:
            for nx,m in gr:
                w,r=spec(flow(ops[nx],BG(h,x,P).on(ops[nx].o,ev),k,m),P/2); print('l %d k %+.3f nx %d m %d |'%(l,k,nx,m),' '.join('%+.4f(%.3f)'%(b,abs(np.angle(a))/np.pi) for a,b in zip(w[:9],r)),flush=True)
