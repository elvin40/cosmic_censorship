"""Q1: the same energy quantities for the true solutions, on the element grids of amplitude_branch/common.py. Uses P0 (without constants), P1=P0+b on the finite-element space, time derivative by Fourier.
prints sup and mean of the extreme generalized eigenvalues of d_t P0 and d_t P1 relative to P0 (or to R0=2int(1-x)tau^2+Var if P0 is not positive)."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../amplitude_branch'); from common import *; from scipy.linalg import eigh
for a in sys.argv[1:]:
    q=a.split(':'); m,ne,k=map(int,q[1:4]); s=BG(q[0],m,ne,k,float(q[4])); n=s.m; H=s.H; W=2*s.w*s.xq; C=s.VA-W@s.VA; Va=C.T@(W[:,None]*C); st=max(1,n//100)
    P0=np.array([2*s.VT.T@((s.w*(s.V@(s.B[i]-s.x)))[:,None]*s.VT)+Va for i in range(n)]); b=np.array([s.b(i) for i in range(n)]); fr=np.fft.fftfreq(n,1/n); fr[n//2]=0; dt=lambda F:np.fft.ifft(2j*np.pi/H*fr[:,None]*np.fft.fft(F.reshape(n,-1),axis=0),axis=0).real.reshape(F.shape)
    dP,db=dt(P0),dt(b); R0=2*s.VT.T@((s.w*(1-s.xq))[:,None]*s.VT)+Va; u,sv,_=np.linalg.svd(R0); Z=u[:,:-1]        # remove the constants
    red=lambda X:Z.T@X@Z; pos=min(eigh(red(P0[i]),red(R0),eigvals_only=True)[0] for i in range(0,n,st)); out=[]
    for i in range(0,n,st):
        ref=red(P0[i]) if pos>1e-6 else red(R0); out.append([f(eigh(red(X),ref,eigvals_only=True)) for X in (dP[i],dP[i]+db[i]) for f in (lambda e:e[0],lambda e:e[-1])])
    out=np.array(out); print(a,'min P0/R0 %.3f, reference %s'%(pos,'P0' if pos>1e-6 else 'R0'),'| dP0: cH %.2f, H<c+> %.2f | dP1: cH %.2f, H<c+> %.2f'%(H*abs(out[:,:2]).max(),H*np.maximum(out[:,1],0).mean(),H*abs(out[:,2:]).max(),H*np.maximum(out[:,3],0).mean()),flush=True)
