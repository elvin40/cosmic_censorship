"""Smooth self-similar interiors as fixed points of the Bondi flow: Newton for rhs(h)=const on Chebyshev nodes. Spectrum, sign of time translation d_u mu, d_u h', convexity."""
import sys; sys.path[:0]=['../delay_direction','..']
from lib import *
from scipy.integrate import solve_ivp
from frw import full
def guess(k2,o):                                   # center-regular self-similar solution up to the cone (FEEDBACK 3.2.1 system plus r, phi)
    k=np.sqrt(k2);q=1-k2;kap=k2/q;a=1/k2; e=1e-4
    # l=-log t from the center; variables w=kH, p, log r, phi ; r_th = r rho=-r p
    def f(l,y): w,p,L,ph=y; return [kap*(1-w)+p*w*(a*w*w+2*w-1),-p-p*p*(1+2*w+a*w*w),p,p*w/k]     # th phi=rho H=-p w/k, d/dl=-th
    s=solve_ivp(f,[-np.log(1-e),16],[kap*e/2,1/e-(2-k2)/(2*q),0,0],rtol=1e-11,atol=1e-13,method='DOP853',dense_output=True); l=np.linspace(-np.log(1-e),16,40000); w,p,L,ph=s.sol(l)
    x=np.exp(L-L[-1]); h=ph+w/k; return np.interp(o.x,np.r_[0,x],np.r_[0,h])  # h=phi+r phi_r=phi+H, H=w/k
def newton(o,h,it=30):
    h=h-h[0]
    for _ in range(it):
        k,a,K=lin(o,h,np.eye(o.N),(1,1,1)); F=k-k[0]; J=(K-K[0])[1:,1:]; d=np.linalg.solve(J,-F[1:]); h=h.copy(); h[1:]+=d*min(1,.5/abs(d).max())
        if abs(d).max()<1e-11: break
    return h,abs(F).max(),abs(d).max()
def report(o,h,name):
    k,a,K=lin(o,h,np.eye(o.N),(1,1,1)); m,t,ze,E=full(o,h); cT=1.
    # dT/dtau=Rc/(u*-u)=-a (self-similar: log R falls at rate -a per tau and 1 per T)
    kT=-a; w=np.linalg.eigvals(K/kT); w=w[np.argsort(-w.real)][:7]; D=o.D; h1=D@h;h2=D@h1; x=o.x; mu=np.r_[0,m]
    du_h1=D@(k/kT+x*h1); du_mu=x*(D@mu); du_h=k/kT+x*h1
    print(f'{name}: k^2={(k[0]/kT)**2:.6f} mu(cone)={m[-1]:.4f} max mu {m.max():.4f}\n   eigenvalues',np.round(w,4))
    for n,v in (('h_x',h1),('h_xx',h2),('d_u h',du_h),('d_u h_x',du_h1),('d_u mu',du_mu[1:]),('E',E)): print('   %-8s min/max|.| %+.4f max/max|.| %+.4f'%(n,v.min()/abs(v).max(),v.max()/abs(v).max()))
if __name__=='__main__':
    for N in (32,48,64):
        o=Ops(N)
        for k2 in (1/3,.57613):
            h,r,d=newton(o,guess(k2,o)); print('N',N,'Newton residual %.1e step %.1e'%(r,d)); report(o,h,'start %.4f'%k2)
