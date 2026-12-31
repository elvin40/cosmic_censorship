"""Self-similar interiors, all 0<K<1 (K=k^2). l=-log t, center l=0, cone l=inf, xi=l/(2q).
w=kH, p=-rho; G=R (w(1+2qp)-K)/(w+K) = R|zeta+theta|/|zeta-theta|.  Mode equation, X=e^{lam T'} e^{-xi} g(xi), nu=lam-1:
 (G^2 g_xi)_xi = [ (G^2)_xi + nu^2 G^2 ] g, g(0)=1.  Cone: g ~ a e^{-nu xi}+gam e^{nu xi} (nu=0: a+gam xi)."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def back(K,p,w):
    q=1-K; Q=1+2*w+w*w/K; dp=-p-p*p*Q; dw=K/q*(1-w)+p*w*(w*w/K+2*w-1); s=w*(1+2*q*p)-K
    return dp,dw,s,p+(dw*(1+2*q*p)+2*q*w*dp)/s-dw/(w+K)          # last: G_l/G
def solve(K,nu=0.,L=60.,x=1e-4,dense=False):
    q=1-K; l0=-np.log(1-x)
    def f(l,y):
        p,w,lR,u,v=y; p=np.exp(p); dp,dw,s,a=back(K,p,w)          # u=log g-free: g=u e^{nu xi}, v=g_xi e^{-nu xi}
        c=1/(2*q); return [dp/p,dw,p,c*(v-nu*u),c*(-(2*a*2*q+nu)*v+(2*a*2*q+nu*nu)*u)]
    # center: w,p series; g=1+... with G~xi^2: (xi^4 g')'=4 xi^3 g => g'=1
    y0=[np.log(1/x-(2-K)/(2*q)),K/q*x/2+K*(4-3*K)/(12*q*q)*x*x,np.log(x),1+(1-nu)*l0/(2*q),1.]
    return solve_ivp(f,[l0,L],y0,rtol=1e-10,atol=1e-13,method='DOP853',dense_output=dense)
def gam(K,nu,L=None):                                             # amplitude of the growing part, nu>0; for nu=0 the slope
    L=L or min(max(40.,25/min(K/(1-K),1)),400.); y=solve(K,nu,L).y; return y[4,-1] if nu==0 else (y[3,-1]+y[4,-1]/nu)/2
def count(K):                                                     # zeros of g at nu=0 on (0,inf)
    L=min(max(40.,25/min(K/(1-K),1)),400.); y=solve(K,0.,L).y; u,v=y[3],y[4]; n=int((np.diff(np.sign(u))!=0).sum())
    return n+int(np.sign(u[-1])*np.sign(v[-1])<0),v[-1],u[-1]
def sch(K):                                                       # sign changes of d_u h and of A, monotonicity of G
    y=solve(K,0.,45.,dense=True); l=np.geomspace(1e-3,45,40000); p,w=np.exp(y.sol(l)[0]),y.sol(l)[1]; q=1-K
    m=p>1e-9; p,w=p[m],w[m]; _,_,s,a=back(K,p,w); h=K+w+w*(w*w/K+2*w-1)+K/q*(1-w)/p
    sc=lambda z:int((np.diff(np.sign(z))!=0).sum()); return sc(h),np.sign(h[-1]),sc(s),s.min()/s.max(),(a/np.maximum(p,1e-300)).min(),sc(a),(w-1).max()
def rates(K,n=400):
    g=np.linspace(1e-3,1.6,n//4); v=[gam(K,z) for z in g]; return [1+brentq(lambda z:gam(K,z),g[i],g[i+1],xtol=1e-10) for i in range(len(g)-1) if v[i]*v[i+1]<0]
if __name__=='__main__':
    from multiprocessing import Pool
    Ks=[.02,.05,.1,.2,.3,.33,1/3,.34,.36,.4,.45,.49,.52,.55,.57613198,.6,.63,.68,.69687900,.7,.71,.74,.76558957,.80935102,.83951104,.86,.88,.9,.92,.94]
    with Pool(9) as P:
        for K,c,s,r in zip(Ks,P.imap(count,Ks),P.imap(sch,Ks),P.imap(rates,Ks)):
            print('K %.5f N(zeros at lam=1) %d gamma(1) %+.4e | rates>1 %s | sign changes d_u h %d, sign at cone %+d | sign changes A %d | G monotone %s (changes of G_l %d) | max w-1 %.3g'%(K,c[0],c[1],np.round(r,5),s[0],s[1],s[2],s[4]>=0,s[5],s[6]),flush=True)
