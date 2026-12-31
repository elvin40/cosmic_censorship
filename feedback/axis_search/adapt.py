"""Coordinates adapted to N for g_eps, g_j: slice eta^2+al rho^2=T^2, z=az*Z*H(rho^2), H chosen so that N sits at |y|=1/ex."""
import sys; sys.path.insert(0,'<repo>/feedback/vertex_search')
from inv import *
from kernel import zero_modes
from scipy.integrate import solve_ivp
def coneN(kind,p):
    """phi(x), N={|z|=eta^q phi(rho/eta)}; integrate from the equator x=1 inward: ((x^2-1)phi'^2-2qx phi phi'+q^2phi^2)=V"""
    if kind=='eps': q=4.; V=lambda x:1+p*p*x**6
    else:
        a=-np.sqrt(2-1/p); q=2+0*a; b=2*a*a-4*a; q=1+p*b/2; V=lambda x:p*p*2**(2/p)*((1-x)**p+(1+x)**p)**b/((2.**p)**0)
    # normalisation of V: lam dz^2 = conf(-deta^2+drho^2): V=conf/lam; g_j conf=j^2 2^{2/j}S^{2a^2-2a}, lam=S^{2a}
    s0=1e-6; C_=np.sqrt(V(1.)/(q-.5)); 
    def f(s,y):                       # y=phi^2, s=1-x ; phi'=-dphi/ds
        x=1-s; ph=np.sqrt(max(y[0],1e-300)); A=x*x-1; B=-2*q*x*ph; D=q*q*ph*ph-V(x); return [-2*ph*(-B-np.sqrt(max(B*B-4*A*D,0)))/(2*A)]
    s=solve_ivp(f,[s0,1-1e-6],[C_*C_*s0],rtol=1e-10,atol=1e-14,dense_output=True,max_step=.01)
    return q,lambda x:np.sqrt(s.sol(np.clip(1-np.asarray(x,float),s0,1-1e-6))[0]),V
def metric(kind,p,al,ex,deg=5):
    q,phi,V=coneN(kind,p); re=1/np.sqrt(1+al); ar=ex*re             # equator rho on slice T=1
    rr=re*np.sqrt((1-np.cos(np.pi*(np.arange(40)+.5)/40))/2); n=np.sqrt(1-al*rr**2); zN=n**q*phi(rr/n); h=zN/np.sqrt((re**2-rr**2)*ex**2/ar**2/1.)*ex   # want zN=H*sqrt(1/ex^2-X^2), X=rho/ar
    h=zN/np.sqrt(1/ex**2-(rr/ar)**2); P=np.polynomial.Polynomial.fit((rr/ar)**2,np.log(h),deg,domain=[0,1/ex**2],window=[-1,1]).convert(); 
    # damp growth outside: keep polynomial
    dP=P.deriv(); fit=np.abs(np.exp(P((rr/ar)**2))/h-1).max()
    k=1/3 if kind=='eps' else 1/(p*(2+np.sqrt(2-1/p))); c=k*q
    def f(x,z):
        o=0*x; r=ar*x; n=np.sqrt(1-al*r*r); w=x*x; Hh=np.exp(P(w)); 
        if kind=='eps': G=n**4+p*p*r**4;H=n*n+p*p*r*r; a=ar*x*p*n*n*(r*r-n*n)/H; A,B,C2=G,H/G,n*n*G/H     # C2=(gphi part)/r^2
        else:
            j=p;aa=-np.sqrt(2-1/j);u,v=n-r,n+r;S=u**j+v**j;Q=sum(v**(2*j-1-i)*u**i for i in range(2*j))*2; A=j*j*2**(2/j)*S**(2*aa*aa-2*aa);B=S**(2*aa);C2=S**(-2*aa)*Q*Q;a=o
        dn=np.stack([k*n,-al*ar*ar*x/n,o,o],1);dX=np.stack([k*r,ar+o,o,o],1);dY=np.stack([o,o,ar+o,o],1)
        dz=np.stack([c*z*Hh,z*Hh*dP(w)*2*x,o,Hh],1); e=dz+a[:,None]*dY; T=lambda w_,t:np.einsum('p,pa,pb->pab',w_,t,t)
        return np.nan_to_num((-T(A,dn)+T(A,dX)+T(B,e)+T(C2,dY))/(A[np.argmin(r)] if False else 1.)/nrm,nan=0.,posinf=0,neginf=0)
    nrm=1. if kind=='eps' else p*p*2**(2/p)*2**(2*(2-1/p)+2*np.sqrt(2-1/p))
    return f,fit
def best(kind,p,n,exs=(1.12,1.2),als=(.1,.2,.3,.45,.6,.8,1.,1.4,2.),over=5,verbose=False):
    S=Solver(n,kind=='eps' and p>0,over=over); r=[]
    for al in als:
        for ex in exs:
            if al*ex**2/(1+al)>=.985: continue
            f,ft=metric(kind,p,al,ex); c=S.fit(f)
            if not S.ok(c): 
                if verbose: print(al,ex,'signature')
                continue
            q=S.bq(c)[0].max(); r.append((S.fine(c),al,ex,q,ft))
            if verbose: print(kind,p,n,'al',al,'ex',ex,'fine Ric %.1e q %.3f hfit %.1e'%(r[-1][0],q,ft))
    return S,sorted([t for t in r if t[3]<0])
if __name__=='__main__':
    for kind,p in (('j',1),('eps',.3),('eps',1.),('eps',2.),('eps',3.),('eps',5.),('j',2),('j',3),('j',4)):
        for n in (10,14):
            S,r=best(kind,p,n); print(kind,p,n,[tuple(float('%.3g'%v) for v in t) for t in r[:3]],flush=True)
