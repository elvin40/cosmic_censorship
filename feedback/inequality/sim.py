"""Scale-invariant form. x=r/r_c(t), r_c = outer ingoing ray, t=-log r_c, xi=-log(1-x), w=h_xi, m=mu/(1-mu).
h_t = (1-rho) h_xi + p th;  p = gam m/x, gam=gb/gb(cone)=exp(-int_x^1 m/y dy), rho=(1-gam)/(1-x), th=(1/x)int_0^x y dh.
A(t)=int m(cone) dt. Complex data h+i*1e-30*eta give the exact linearization (complex step)."""
import numpy as np, scipy.sparse as sp
from scipy.signal import lfilter
EPS=1e-30
class Grid:
    def __init__(s,X,d):
        s.d=d; s.N=N=int(round(X/d))+1; s.xi=np.arange(N)*d; s.x=-np.expm1(-s.xi); s.e=np.exp(-s.xi)
        def diffm(off):                                  # first derivative, 6-point stencil shifted inside the domain
            R,C,V=[],[],[]; cache={}
            for i0 in range(N):
                i=min(i0,N-4); j0=min(max(i+off,0),N-6); k=j0-i      # last 3 nodes: slope copied from node N-4 (inflow end)
                if k not in cache:
                    z=np.arange(k,k+6.); cache[k]=np.linalg.solve(np.vander(z,6,increasing=True).T,np.eye(6)[1])/d
                R+=[i0]*6; C+=range(j0,j0+6); V+=list(cache[k])
            return sp.csr_matrix((V,(R,C)),shape=(N,N))
        s.D=diffm(-2)                                    # biased to larger xi = upwind
        R,C,V,U=[],[],[],[]                              # cell integrals: cubic, plain and with weight e^{-(xi'-xi_i)}
        for i in range(N-1):
            j0=min(max(i-1,0),N-4); z=np.arange(j0-i,j0-i+4.); c=np.linalg.solve(np.vander(z,4,increasing=True).T,1/np.arange(1,5.))*d
            R+=[i]*4; C+=range(j0,j0+4); V+=list(c); U+=list(c*np.exp(-z*d))
        s.I=sp.csr_matrix((V,(R,C)),shape=(N-1,N)); s.Iw=sp.csr_matrix((U,(R,C)),shape=(N-1,N))
    def cum(s,f): return np.concatenate([[0],np.cumsum(s.I@f)])
    def tail(s,f):                                       # e^{xi} int_xi^inf f e^{-xi'} dxi'
        c=np.concatenate([s.Iw@f,[f[-1]]]); return lfilter([1],[1,-np.exp(-s.d)],c[::-1])[::-1]
    def geo(s,h):
        x,e=s.x,s.e; w=s.D@h; dv=lambda a: np.concatenate([[0],a[1:]/x[1:]])
        th=dv(s.cum(x*w)); g=np.exp(s.cum(dv(th*th*e))); q=dv(s.cum(g*th*th*e)); m=q/(g-q)
        mx=dv(m); R=s.tail(mx); G=e*R; gam=np.exp(-G); rho=R*np.where(np.abs(G)>1e-30,-np.expm1(-G)/np.where(np.abs(G)>1e-30,G,1),1); p=gam*mx
        return dict(w=w,th=th,g=g,m=m,gam=gam,rho=rho,p=p,a=m[-1])
    def rhs(s,h): q=s.geo(h); return (1-q['rho'])*q['w']+q['p']*q['th'], q['a']
    def run(s,h,tend,dt=None,store=1):
        dt=dt or 0.6*s.d; n=int(np.ceil(tend/dt)); dt=tend/n; A=0; L=[(0.,A,h)]
        for i in range(n):
            k1,a1=s.rhs(h);k2,a2=s.rhs(h+dt/2*k1);k3,a3=s.rhs(h+dt/2*k2);k4,a4=s.rhs(h+dt*k3)
            h=h+dt/6*(k1+2*k2+2*k3+k4); A=A+dt/6*(a1+2*a2+2*a3+a4)
            if (i+1)%store==0 or i==n-1: L.append(((i+1)*dt,A,h))
        return L
