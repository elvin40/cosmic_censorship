"""Exact families with an extra Killing field d_z in the solver coordinates: g_eps (twist, eps=0 Kasner) and g_j (no twist, j=1 Kasner).
Source of the closed forms: public repository SRestia/strong-cosmic-censorship; Ric=0 rechecked here numerically."""
from inv import *
def g_eps(eps,al,ar,az):
    def f(x,z): 
        k,c=1/3,4/3; r=ar*x; n=np.sqrt(1-al*r*r); G=n**4+eps**2*r**4; H=n*n+eps**2*r*r; a=eps*r*n*n*(r*r-n*n)/H; B=H/G   # a=A/rho
        return pull(x,z,n,G,B,a,n*n*G/H,k,c,al,ar,az)
    return f
def g_j(j,al,ar,az):
    a=-np.sqrt(2-1/j); k=1/(j*(2-a)); c=(2-2*a)/(2-a)
    def f(x,z):
        r=ar*x; n=np.sqrt(1-al*r*r); u,v=n-r,n+r; S=u**j+v**j
        q=sum(v**(2*j-1-i)*u**i for i in range(2*j))*2      # W/rho
        lam=j*j*2**(2/j)*S**(2*a*a-2*a); nrm=1/(lam[np.argmin(r)] if 0 else j*j*2**(2/j)*2**(2*a*a-2*a)); 
        return pull(x,z,n,lam*nrm,S**(2*a)*nrm,0*x,S**(-2*a)*q*q*nrm,k,c,al,ar,az)
    return f
def pull(x,z,n,A,B,a,C2,k,c,al,ar,az):
    o=0*x; r=ar*x
    dn=np.stack([k*n,-al*ar*ar*x/n,o,o],1); dX=np.stack([k*r,ar+o,o,o],1); dY=np.stack([o,o,ar+o,o],1); dz=np.stack([c*az*z,o,o,az+o],1)
    e=dz+a[:,None]*dY; T=lambda w,p:np.einsum('p,pa,pb->pab',w,p,p)
    return np.nan_to_num(-T(A,dn)+T(A,dX)+T(B,e)+T(C2,dY),nan=0.,posinf=0,neginf=0)
def setup(S,kind,p,al=.5,ex=1.18):
    """choose ar so that the N equator (rho=eta) is at |y|=1/ex; az by scan so that the sphere is spacelike"""
    ar=ex/np.sqrt(1+al)
    for az in np.exp(np.linspace(-3,3,121)):
        c=S.fit((g_eps if kind=='eps' else g_j)(p,al,ar,az))
        if S.ok(c) and S.bq(c)[0].max()<-.03: return c,(al,ar,az)
    return None,None
if __name__=='__main__':
    import json; from coneN import Cone; 
    for kind,P in (('eps',(0,.3,.6,1.,2.)),('j',(1,2,3,4))):
        for p in P:
            for n in (10,14):
                best=None
                for al in (.3,.5,.8,1.2,2.):
                    S=Solver(n,kind=='eps' and p>0); c,par=setup(S,kind,p,al)
                    if c is None: continue
                    m=S.fine(c)
                    if best is None or m<best[0]: best=(m,S,c,par)
                if best is None: print(kind,p,n,'no containing ellipsoid'); continue
                m,S,c,par=best; m0=m; q=S.bq(c)[0].max()
                C0=Cone(S,c,deg=20,nt=65); r=C0.report(); s=summary(S,c)
                print(kind,p,n,'par',np.round(par,3),'Ric %.1e'%m0,'q %.2f'%q,'psi %.5f'%s['psi'],{k:(np.round(v,5) if not isinstance(v,float) or v>1e-3 else '%.1e'%v) for k,v in r.items() if k!='sig'},flush=True)
                if n==14: np.save(f'exact_{kind}_{p}.npy',c)
