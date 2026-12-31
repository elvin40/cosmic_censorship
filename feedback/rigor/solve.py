"""args: start.npz out.npz M N : Newton, prints decay of the coefficients"""
import sys,time
from rt import *
z=np.load(sys.argv[1]); M,N=int(sys.argv[3]),int(sys.argv[4]); s=RT(M,N); t=time.time(); mu,C=s.newton(float(z['mu']),s.proj(pad(z['C'],M,N))); np.savez(sys.argv[2],mu=mu,C=C)
a=abs(C).max(0); am=a.max(1); an=a.max(0); fit=lambda v,i,j:(v[i]/v[j])**(1/(j-i)); print('M N',M,N,'2K %.13f mu %.15f'%(2*s.K(mu,C),mu),'mean a %.12f'%(1-2*np.pi*mu/s.K(mu,C)),'time %.0f'%(time.time()-t))
print(' max over n at m=',{m:'%.1e'%am[m] for m in range(1,M,max(1,M//10)|1)}); print(' max over m at n=',{n:'%.1e'%an[n] for n in range(0,N,N//10)}); print(' l1 norms (k1,k2): ',{(k1,k2):np.round(norm(C,k1,k2),2).tolist() for k1,k2 in ((1,1),(65/64,1.1),(65/64,1.25))})
