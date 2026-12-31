"""Branch E: boundary conformal class Einstein, real p,q. h=dr^2+a^2 S^p+b^2 E^q, Ric(E)=lam (sphere: lam=q-1). Roots b0; check k~e^{-(n-1)r}, k!=0."""
import numpy as np, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
kw=dict(method='DOP853',rtol=1e-12,atol=1e-30)
def run(p,q,lam,b0,r1,te=None):
    n=p+q; r=1e-3*min(b0/np.sqrt(max(lam,1e-9)),1); b2=(n*b0+lam/b0)/(p+1); a3=(n-q*b2/b0)/(6*p)
    def rhs(r,y):
        a,A,L,B,f,g=y   # A=a', L=log b, B=b'/b
        return [A,a*n-(p-1)*(A*A-1)/a-q*A*B, B, n+lam*np.exp(-2*L)-q*B*B-p*A/a*B, g,(n+1)*f-(p*A/a+q*B)*g]
    y=[r+a3*r**3,1+3*a3*r*r,np.log(b0+b2*r*r/2),b2*r/b0,1+(n+1)*r*r/(2*(p+1)),(n+1)*r/(p+1)]
    return solve_ivp(rhs,(r,r1),y,t_eval=te,**kw)
def ratio(p,q,lam,b0,R=7.):
    a,A,L,B,f,g=run(p,q,lam,b0,R).y[:,-1]; return np.exp(L)*(1+B)/(a+A)     # removes e^{-2r} term
def roots(p,q,lam,lo,hi,N,target):
    g=np.geomspace(lo,hi,N); v=[ratio(p,q,lam,x)/target-1 for x in g]
    return [brentq(lambda x:ratio(p,q,lam,x)/target-1,g[i],g[i+1],xtol=1e-14*g[i],rtol=1e-12) for i in range(N-1) if v[i]*v[i+1]<0][::-1]
def kcheck(p,q,lam,b0):
    s=run(p,q,lam,b0,4.,[2.5,3,3.5,4]); n=p+q; a,A,L,B,f,g=s.y; return ((B*g-f)*np.exp((n-1)*s.t))
if __name__=='__main__':
    print('p=2, lam=1, target S/R=1'); 
    for q in (4,3,2,1.5,1,.5,.2,.1,.05,.02,1e-3):
        R=roots(2,q,1.,2e-4,3,60,1.); print('q',q,'D',4+q,'b0',np.round(R,6),'k*e^{(n-1)r} at r=2.5..4 (member 0 = first b0<1):',np.round(kcheck(2,q,1.,[x for x in R if x<.95][0]),4),'rate D-3 =',1+q,flush=True)
    print('p=q=m, unit spheres, target S/R=1')
    for m in (3,2,1.5,1.2,1.1,1.05,1.02,1.01):
        R=roots(m,m,m-1,1e-6,3,90,1.); print('m',m,'D',2*m+2,'b0',np.array(R),flush=True)
        if R: print('    k check',kcheck(m,m,m-1,R[0]))
    print('p=q=1 flat: ',kcheck(1,1,0.,1.))
