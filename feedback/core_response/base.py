"""Backgrounds (state.py of front_passage, copied class St with one more entry for solution 5), trajectory of the comparison function, and the characteristic grid.
psi_* : N[psi_0]=X^2/(1+X^2), X=x/rho_c(t0); psi_1=S_H psi_0 is the start of the comparison trajectory (START=1) or the leading mode (START=mode). Only the background enters psi_1."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','4'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','4'); sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../front_passage']; import state; from state import *
D=os.path.dirname(os.path.abspath(__file__)); T0=.6
state.GR.update(s5A=(800,44,12,.005),s5B=(1000,52,14,.003)); state.D=D
def evm(o,x):                                             # vectorized version of full.S.ev
    x=np.atleast_1d(x); y=np.arcsinh(x/o.eps); L=o.br[1]; e=np.clip((y/L).astype(int),0,o.ne-1); M=o.ev1((y-o.br[e])/L); r=np.zeros((len(x),o.nx)); r[np.arange(len(x))[:,None],e[:,None]*(o.k-1)+np.arange(o.k)]=M; return r
def bgrd(nm,ref=1):
    n,ne,k,eps=state.GR[nm]; return St(nm,n=int(n*ref),ne=ne,k=k,eps=eps)
def traj(c,verb=False):
    """U1: (n+1,nx) trajectory of psi_1 from t0 to t0+H, fixed label of C, continuing sign frame; also end of psi_0"""
    f=D+'/data/tr_%s.npz'%c.tag; i=c.ph(T0); s=c.s
    if not os.path.exists(f):
        c.setN(i); X=s.x/c.rc[i]; u=np.linalg.pinv(np.vstack([c.Nop,s.mean]),rcond=1e-10)[:,:s.nx]@(X**2/(1+X**2)); u=u-u[0]; P=np.eye(s.nx); W=[np.c_[u]]
        S=np.zeros((c.n+1,s.nx)); S[0]=u; Q=np.eye(s.nx)
        for j in range(c.n): Q=c.step((i+j)%c.n)@Q; S[j+1]=0      # full map
        u1=Q@u; w,V=np.linalg.eig(Q); b=w.real.argmax() if abs(w.real).argmax()==w.real.argmax() else abs(w.real).argmax(); md=V[:,b].real; o=np.argsort(-abs(w))[:6]
        A=np.c_[u1/abs(u1).max(),md/abs(md).max()]; R=np.zeros((c.n+1,s.nx,2)); R[0]=A
        for j in range(c.n): R[j+1]=c.step((i+j)%c.n)@R[j]
        np.savez(f+'.tmp.npz',i=i,R=R,w=w[o]); os.replace(f+'.tmp.npz',f)
    z=np.load(f); assert int(z['i'])==i; return i,z['R'],z['w']
if __name__=='__main__':
    for nm in sys.argv[1].split(','):
        c=bgrd(nm,float(sys.argv[2]) if len(sys.argv)>2 else 1); import time; t=time.time(); i,R,w=traj(c); print(nm,'n',c.n,'nx',c.s.nx,'H %.5f'%c.H,'rho_c(t0) %.5f'%c.rc[i],'rates',np.round(np.log(abs(w))/c.H,4),'%.0fs'%(time.time()-t),flush=True)
