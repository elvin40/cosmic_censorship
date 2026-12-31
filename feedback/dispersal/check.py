"""Checks for DISPERSAL.md. M=1, a=0, one mode each. No theorem depends on them.
(1) exponents of glued data. (2) scalar, l=0, near-zone quadratic term + null form, data = tail r^-s cut at rho, slow amplitude eta:
size of nonlinear effect near the hole, uniform in rho? versus the fast weight, which grows.
(3) l=2 Regge-Wheeler shell at r~rho: r^{5/2+d}|d_v^2 psi| on the outgoing cone u=T (proxy for r^{7/2+d}|alpha|)."""
import numpy as np
h=.2; dt=.1
def grid(T,l,spin):
    x=np.arange(-T/2-80,T+900.,h); y=np.where(x>4,np.log(np.maximum(x,4.1)/2),(x-2)/2)
    for _ in range(80): y=y-(2+2*np.exp(y)+2*y-x)/(2*np.exp(y)+2)
    r=2+2*np.exp(y); f=np.exp(y)/(1+np.exp(y)); return x,r,f,f*(l*(l+1)/r**2+(1-spin**2)*2/r**3)
def st(z):
    z=np.clip(z,1e-9,1-1e-9); a=np.exp(-1/z); return a/(a+np.exp(-1/(1-z)))
def d2(u):
    w=np.zeros_like(u); w[1:-1]=(u[2:]-2*u[1:-1]+u[:-2])/h**2; return w
def dx(u):
    w=np.zeros_like(u); w[1:-1]=(u[2:]-u[:-2])/(2*h); return w
def evolve(p,q,V,T,N=None,rec=None):
    F=lambda u,ut: d2(u)-V*u+(N(u,ut) if N else 0)
    u0=p; u1=p+dt*q+dt*dt/2*F(p,q); utold=q
    for k in range(1,int(T/dt)):
        ut=(u1-u0)/dt+dt/2*(F(u1,utold))          # second order at t_k
        u2=2*u1-u0+dt*dt*F(u1,ut); utold=(u2-u0)/(2*dt)
        if not np.isfinite(u2).all(): return False
        u0,u1=u1,u2
        if rec: rec((k+1)*dt,u1)
    return True
# (1) p_s size of the glued annulus: need sqrt(DE_r/r) r^s ->0 and DE_r >> r*eps_in^2 + 1/r + |dC|/r+|dJ|/r
s=.75
print("(1) r, r*eps^2, DE, |dJ|/(r DE), cost r^s sqrt(DE/r)")
prev=9e9
for r in 10.**np.array([4,8,12,16,20]):
    o=1/np.log(r)                         # tail = o(r) r^-s
    e2=r*(o*r**-s+1/r)**2; DE=e2/np.sqrt(o)
    cost=r**s*np.sqrt(DE/r); dJ=o**2*r**(2-2*s)
    print("%.0e %.1e %.1e %.2e %.3f"%(r,e2,DE,dJ/(r*DE),cost)); assert cost<prev and e2/DE<1 and dJ/(r*DE)<1; prev=cost
# (2)
print("(2) scalar with near-zone (phi_t)^2 and null form, eta fixed, tail cut at rho")
for eta in (.1,.3):
  for rho in (50,100,200,400):
    T=6*rho+100; x,r,f,V=grid(T,0,0); i=np.argmin(abs(r-6)); cut=st((r-4)/6)*(1-st((r-rho)/rho))
    p=eta*cut*r**(1-s); q=eta*cut*r**-s
    near=(1-st((r-6)/6))
    def N(u,ut):
        ph=u/r; pt=ut/r; px=dx(ph); return r*(near*f*pt**2+(pt**2-px**2))
    L=[];M=[]
    evolve(p,q,V,T,None,lambda t,u:L.append((t,u[i]/6))); ok=evolve(p,q,V,T,N,lambda t,u:M.append((t,u[i]/6)))
    L=np.array(L);M=np.array(M)
    if not ok: print(eta,rho,"blow-up"); continue
    late=L[:,0]>rho/2
    e=abs(M[:,1]-L[:,1])
    print("eta %.1f rho %3d  sup|nl-lin|/sup|lin| all t %.3f, t>rho/2 %.3f ; fast weight size eta*rho^{1.51-s}=%.1f"%(eta,rho,e.max()/abs(L[:,1]).max(),e[late].max()/abs(L[late,1]).max(),eta*rho**(1.51-s)))
# (3)
print("(3) l=2 shell amplitude rho^-s; Q=max_{r>10} r^{5/2+.01}|d_v^2 psi| on u=T")
for rho in (25,50,100):
    Ts=[m*rho for m in (0,1,2,4,8)]; Tm=Ts[-1]+16*rho; x,r,f,V=grid(Tm,2,2); z=r/rho; b=z**8*np.exp(-2*z*z)
    snap={T:[] for T in Ts}; hist=[]
    def rec(t,u,last=[None]):
        for T in Ts:
            j=np.searchsorted(x,t-T)
            if 0<j<len(x)-1 and r[j]>10: snap[T].append((t+x[j],np.interp(t-T,x,u),r[j]))
    evolve(b*r**(1-s),b*r**-s,V,Tm,None,rec); out=[]
    for T in Ts:
        a=np.array(snap[T])[::20]; v=a[:,0]; g=np.gradient(np.gradient(a[:,1],v),v); out.append((a[:,2]**2.51*abs(g))[3:-3].max())
    print("rho",rho,"T/rho=0,1,2,4,8:",np.round(out,3))
