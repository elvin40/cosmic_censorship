"""RT condition (d): 2mu+xi(w1-w2+P w2)>0 for |xi|<xi*=(k2+1/k2)/2. Grid values + derivative bounds (sum of absolute coefficients); rounding allowance 1e-9. The true solution differs by at most (1+2*xi*...)R, R~1e-9."""
from common import *
z=np.load('data/ref3.npz'); w,mu=z['w'],float(z['mu']); k2=1.15; M,N=w.shape[1:]; sg=1-2*(np.arange(N)%2); h=w[0]-w[1]+w[1]*sg      # odd in xi
xs=(k2+1/k2)/2; m=np.arange(M); n=np.arange(N); wt=abs(h)*np.where(m==0,1,2)[:,None]*np.where(n==0,1,2); A,B=2048,2048
e=lambda k:np.exp(1j*np.outer(2*np.pi*np.arange(A)/A,k/2)); th=np.pi*np.arange(B+1)/B; f=np.real(e(m)*np.where(m==0,1,2)@h@(np.where(n==0,1,2)[:,None]*np.cos(np.outer(n,th)))); g=2*mu+np.cos(th)*f       # |xi|<=1, tau in [0,2 pi), all m even
S=wt.sum(); Lt=(wt*m[:,None]/2).sum(); Lh=(wt*n).sum()+S; lo=g.min()-Lt*np.pi/A-Lh*np.pi/2/B-1e-9
ex=(wt*(xs*np.cosh(n*np.log(k2))-1)).sum()                # |xi T_n(xi)-+...| for 1<=|xi|<=xi*
print('grid minimum %.4f, lower bound on |xi|<=1: %.4f, extra loss for 1<|xi|<xi*: %.4f'%(g.min(),lo,ex)); i=np.r_[0,B]; e1=g[:,i].min()-Lt*np.pi/A-1e-9; print('at xi=+-1 lower bound %.4f'%e1,'-> outside >= %.4f'%(e1-ex)); print('nonzero coefficient m=1 of w4: %.3f'%abs(w[3][1]).max())
