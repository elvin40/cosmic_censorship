"""Second discretization of the operator of normal.py: solution 1 recomputed with ladder/full.py (Chebyshev elements in asinh(x/eps), upwind, x up to X1>1, C inside the grid).
fe.py NT NE K   -> spectrum for l=0,1,2 and k list"""
from normal import *; sys.path.insert(0,D0+'/../ladder'); from full import S
from scipy.special import roots_jacobi
nt,ne,K=map(int,sys.argv[1:4]); ks=[float(a) for a in sys.argv[4].split(',')]; ls=[int(a) for a in sys.argv[5].split(',')]
h,x,P,ev=load('1'); s=S(nt,ne,K,.1,X1=1.05); c=np.fft.fft(np.r_[h,-h],axis=0)/128; q=np.fft.fftfreq(128,1/128)
h0=np.real(np.exp(1j*np.pi*np.outer(np.arange(nt)/nt,q))@c)@ev(np.minimum(s.x,1)).T
h1,H,ok=s.newton(h0,P/2,verb=False,tol=1e-8); print('FE nx',s.nx,'nt',nt,'converged',ok,'P %.8f'%(2*H),flush=True)
np.savez('fe_%d_%d_%d.npz'%(nt,ne,K),h=h1,H=H)
cc=np.fft.fft(np.r_[h1,-h1],axis=0)/(2*nt); kk=np.fft.fftfreq(2*nt,1/(2*nt)); bh=lambda t:np.real(np.exp(1j*np.pi/H*np.outer(t,kk))@cc)
xi=s.xi; I=np.eye(s.nx)
def Aop(p):
    q,w=roots_jacobi(40,0,p-1); q=(1+q)/2; w=w/w.sum(); return np.array([w@s.ev(v*q) for v in s.x])
def L(h,l,k,Al):
    th,G,B=s.fields(h); up=(B-s.x>=0)[:,:,None]; ph=h-th; pt=s.rhs(h)@s.A.T; px=th*xi; px[:,0]=(s.D@ph.T).T[:,0]; sx=s.x; m=(G-B)*xi
    Q=(I-Al)*xi[:,None]; Q[0]=s.D[0]*(1/(l+2)); W=k*sx*(B*px**2-(pt+sx*px)*px)
    return np.where(up,(B-sx)[:,:,None]*s.D,(B-sx)[:,:,None]*s.DL)-l*I+(l*B)[:,:,None]*Q+m[:,:,None]*(I-(1/(l+1)+l)*Al)+W[:,:,None]*Al/(l+1)
for l in ls:
    Al=Aop(l+1.)
    for k in ks:
        m=2*nt; dt=H/m; r=np.sqrt(3)/6; M=I
        for i in range(m):
            a=L(bh((i+.5+np.array([-r,r]))*dt),l,k,Al); M=expm(dt/2*(a[0]+a[1])+np.sqrt(3)/12*dt*dt*(a[1]@a[0]-a[0]@a[1]))@M
        w,rt=spec(M,H); print('l %d k %+.3f |'%(l,k),' '.join('%+.5f(%.3f)'%(b,abs(np.angle(a))/np.pi) for a,b in zip(w[:9],rt)),flush=True)
