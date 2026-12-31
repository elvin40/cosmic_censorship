"""Lower bound for j = J/(2 mu) = 1 - xi (w2 - P w2 - w3 + P w3)/(2 mu) on all tau, 0<=xi<=1 (INTERIOR.md 3.2).
argument 'refa' (default): bound valid for the exact solution 1 (data file of RT, their proved error 2^-25 in l1 norm, |mu-mu_A|<=1e-80+43*2^-40).
argument file.npz (mu,C): grid minimum only, NUMERICAL. Run with ../rigor/.venv/bin/python, one thread."""
import os,sys
os.environ['OMP_NUM_THREADS']='1'; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../rigor'); sys.dont_write_bytecode=True
import numpy as np
from rt import load_refa
a=sys.argv[1] if len(sys.argv)>1 else 'refa'
if a=='refa': mu,C=load_refa(H+'/../rigor/ref/RefA.dat')
else: z=np.load(a); mu,C=float(z['mu']),z['C']
b,c=C[1],C[2]; M,N=b.shape; m,n=np.arange(M),np.arange(N)
D=(b-c)*(1-(-1.)**n)                                    # w2-Pw2-w3+Pw3 : only odd n
D=D*np.outer(np.where(m==0,1,2),np.where(n==0,1,2))     # f = Re sum D_mn exp(i m tau/2) cos(n th)
assert abs(D[1::2]).max()==0                            # period 2 pi in tau
nt,nx=1201,2401; tau=2*np.pi*np.arange(nt)/nt; th=np.pi/2*np.arange(nx)/(nx-1); xi=np.cos(th)
f=(np.exp(.5j*np.outer(tau,m))@D@np.cos(np.outer(n,th))).real; j=1-xi*f/(2*mu); i=np.unravel_index(j.argmin(),j.shape)
print(a,'mu %.12f grid min of j %.6f at tau %.4f xi %.4f'%(mu,j.min(),tau[i[0]],xi[i[1]]))
S=abs(D).sum(); Lt=(abs(D)*m[:,None]/2).sum(); Lx=(abs(D)*n).sum()+S                    # Lipschitz constants of xi f in tau, theta
ht,hx=np.pi/nt,np.pi/4/(nx-1); grid=(Lt*ht+Lx*hx)/(2*mu); rnd=1e-10*S/(2*mu)            # rounding: (M+N+10)*u*S far below 1e-10 S
if a=='refa':
    dw=4*2.**-25; dmu=43*2.**-40+1e-15; true=(dw+S*dmu/mu)/(2*(mu-dmu))
    low=j.min()-grid-rnd-true; print('Lipschitz sums %.3f %.3f grid error %.5f rounding %.1e reference error %.1e'%(Lt,Lx,grid,rnd,true)); print('LOWER BOUND j >= %.4f'%low); assert low>0
    # control: 1-2m/r = (mu-xi w2^+)(mu-xi w2^-)/(mu+xi^2 Q)^2 ; w2^+=-Pw2, 2 xi Q = w1-w2+Pw2
    g=lambda v:(np.exp(.5j*np.outer(tau[::10],m))@(v*np.outer(np.where(m==0,1,2),np.where(n==0,1,2)))@np.cos(np.outer(n,th[::10]))).real
    s=(-1.)**n; x=xi[::10]; w1,w2,Pw2=g(C[0]),g(b),g(b*s); q=mu+x*(w1-w2+Pw2)/2; h=(mu+x*Pw2)*(mu-x*w2)/q**2; print('control: max 2m/r in the past cone %.5f ; on the cone %.5f'%((1-h).max(),(1-h[:,0]).max()))
