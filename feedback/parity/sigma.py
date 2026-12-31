"""Einstein-SU(2) sigma model, corotational (Bizon-Wasserman gr-qc/0006034, eqs. 8-12). Self-similar solutions F_n, their rates, and the type of their exterior.
F=rho*u(s), Pi=rho*p(s), s=rho^2; polynomials in s on (0,X^2], past the cone. Rates: eigenvalues of the exact linearization (complex step). Rate 1 = time shift."""
import os; os.environ['OMP_NUM_THREADS']='4'
import numpy as np, sys
from numpy.polynomial import chebyshev as C
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def grid(N,S,L):                      # s = L*(e^{k y}-1)-type map clusters nodes near s=0 for large central slope
    th=np.pi*(2*np.arange(N)+1)/(2*N-1); c=-np.cos(th-np.pi/(2*N-1)*1) ; c=np.sort(-np.cos(2*np.pi*np.arange(N)/(2*N-1)))*-1; c=np.sort(c)  # Radau nodes incl. +1, not -1
    k=np.log(1+S/L); y=(c+1)/2; s=L*np.expm1(k*y); V=C.chebvander(c,N-1); Vi=np.linalg.inv(V)
    dV=np.array([C.chebval(c,C.chebder(e)) if j else 0*c for j,e in enumerate(np.eye(N))]).T
    D=(dV@Vi)*(2/(L*k*np.exp(k*y)))[:,None]
    iV=np.array([C.chebval(c,C.chebint(e,lbnd=-1)) for e in np.eye(N)]).T   # integral dc
    # integral ds = int f * ds/dc dc
    I=(iV@Vi)*(L*k*np.exp(k*y)/2)[None,:]
    return s,D,I,np.linalg.inv(np.eye(N)+2*s[:,None]*D)
def rhs(v,al,o):
    s,D,I,Ji=o; N=len(s); u,p=v[:N],v[N:]; rho=np.sqrt(s); us=D@u; F=rho*u; Phi=u+2*s*us
    E=I@(.5*al*(Phi**2+s*p**2)); A=np.exp(-E)*(Ji@(np.exp(E)*(1-2*al*np.sin(F)**2))); ed=np.exp(E); G=ed*A
    du=-u-2*s*us+G*p
    dp=-2*p-2*s*(D@p)+G*(4*s*(D@us)+10*us)+2*u*ed*(A-np.sin(2*F)/(2*F))/s+2*(D@G)*Phi
    return np.r_[du,dp],A,ed
def jac(v,al,o):
    n=len(v); J=np.zeros((n,n))
    for j in range(n): z=v.astype(complex); z[j]+=1e-30j; J[:,j]=rhs(z,al,o)[0].imag/1e-30
    return J
def flat(a,X):                        # alpha=0 profile with central slope a
    f=lambda r,y:[y[1],-2*y[1]/r+np.sin(2*y[0])/(r*r*(1-r*r))]
    e=1e-3/a; return solve_ivp(f,[e,X],[a*e,a],rtol=1e-12,atol=1e-14,dense_output=True)
def slopes():
    g=lambda a:flat(a,1-1e-6).y[0,-1]-np.pi/2
    return [2.]+[brentq(g,*b,xtol=1e-11,rtol=1e-13) for b in ((15,30),(180,300))]
def start(n,o,a):
    s=o[0]; r=np.sqrt(s)
    if n==0: u=2*np.arctan(r)/r
    else:
        q=flat(a,1-1e-4); u=np.empty_like(r); m=r<.98; u[m]=q.sol(r[m])[0]/r[m]
        g=np.linspace(.8,.98,60); P=C.Chebyshev.fit(g,q.sol(g)[0],10); u[~m]=P(r[~m])/r[~m]
    return np.r_[u,u+2*s*(o[1]@u)]    # Pi=rho F_rho at alpha=0
def newton(v,al,o):
    for i in range(30):
        d=np.linalg.solve(jac(v,al,o),-rhs(v,al,o)[0]); v=v+d
        if abs(d).max()<3e-8*abs(v).max(): break
    else: raise RuntimeError('newton')
    return v
def horizon(v,al,o):                  # b = rho F_rho at z=1
    s,D,I,_=o; N=len(s); _,A,ed=rhs(v,al,o); z=np.sqrt(s)/(ed*A); i=np.argmax(z>1); w=np.linalg.solve(np.vander(s[i-3:i+3]-s[i],increasing=True),np.c_[z,np.sqrt(s)*v[:N],s*2*(D@(np.sqrt(s)*v[:N])),A][i-3:i+3])
    x=brentq(lambda x:np.polyval(w[::-1,0],x)-1,s[i-1]-s[i],0); q=lambda j:np.polyval(w[::-1,j],x); return np.sqrt(s[i]+x),q(1),q(2),q(3)
def exterior(b,al):
    f=lambda x,y:[-1+al*(1-y[0]**2)*(y[3]/y[1])**2,-2*al*y[0]*y[3]**2/y[1],y[3]/y[1],np.sin(2*y[2])/(y[0]**2-1)]
    e=1e-6; A0=1-2*al; ev1=lambda x,y:y[0]+1-1e-5; ev2=lambda x,y:y[1]-1e-3
    ev1.terminal=ev2.terminal=True; q=solve_ivp(f,[e,60],[1-e,A0-2*al*A0*b*b*e,np.pi/2+b*e,A0*b+b*e-2*0*e],rtol=1e-11,atol=1e-13,events=[ev1,ev2],method='DOP853')
    return ('naked' if len(q.t_events[0]) else 'trapped' if len(q.t_events[1]) else '?'),q.t[-1],q.y[1].min()
if __name__=='__main__':
    n=int(sys.argv[1]); a=slopes()[n]; L=[10.,3e-2,1e-4][n]
    als=[float(x) for x in sys.argv[3:]]
    for N in map(int,sys.argv[2].split(',')):
        o=grid(N,1.12**2,L); v=start(n,o,a); al0=0.
        for al in als:
            for q in np.linspace(al0,al,max(2,int(np.ceil((al-al0)/.02))+1))[1:] if al>al0 else [al]: 
                rc=horizon(v,al0,o)[0] if al0 else 1.
                v=newton(v,q,o)
            al0=al; rc,Fc,b,Ac=horizon(v,al,o); ev=np.linalg.eigvals(jac(v,al,o)); ev=ev[np.argsort(-ev.real)][:6]
            print(f'n={n} N={N} alpha={al:.4f} central slope {v[0]:.5f} res {abs(rhs(v,al,o)[0]).max():.0e} rho_c {rc:.5f} F_c-pi/2 {Fc-np.pi/2:.1e} b {b:.6f} max(2m/r inside) {1-rhs(v,al,o)[1].min():.3f}',('exterior',)+exterior(b,al),'rates',np.round(ev,4),flush=True)
