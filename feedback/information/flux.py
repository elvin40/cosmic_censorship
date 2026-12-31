"""Flux identity for the reduced symplectic form on outgoing cones.
psi = rF, equation in Bondi coordinates (g -> 1 at infinity, u = Bondi time):
  psi_u = 1/2 [ gb r F_r + int_0^r ( gb F_r - g W'(F)/r ) dr ],  (r gb)_r = g(1-2 al W), (log g)_r = al r F_r^2
Models: scalar (al=1, W=0); sigma (al, W = sin^2 F, W' = sin 2F).
Omega_u(1,2) = int (psi1 psi2' - psi2 psi1') dr;  claim: Omega_u + int (Xi1 Xi2' - Xi2 Xi1') du = const.
Linearized fields: complex step (exact to rounding). Chebyshev collocation, x in [0,1], r = L x/(1-x)."""
import sys, numpy as np
def cheb(N):
    j=np.arange(N+1); x=np.cos(np.pi*j/N); c=np.where((j==0)|(j==N),2.,1.)*(-1.)**j
    X=np.tile(x,(N+1,1)).T; D=np.outer(c,1/c)/(X-X.T+np.eye(N+1)); D-=np.diag(D.sum(1)); return D,x
class G:
    def __init__(s,N,L):
        D,x=cheb(N); x=(1-x)/2; D=-2*D            # x[0]=0 centre, x[N]=1 scri
        s.N,s.x,s.D=N,x,D
        A=D.copy(); A[0]=0; A[0,0]=1; I=np.linalg.inv(A); I[:,0]=0; s.I=I     # integral from 0
        s.w=I[-1]
        with np.errstate(divide='ignore'): s.r=L*x/(1-x)
        s.L=L; s.drdx=np.empty(N+1); s.drdx[:-1]=L/(1-x[:-1])**2; s.drdx[-1]=np.inf
def rhs(psi,G,al,sig,full=False):
    x,L=G.x,G.L; om=1-x
    # F = psi (1-x)/(L x); at 0 use derivative
    q=np.empty_like(psi); q[1:]=psi[1:]/x[1:]; q[0]=G.D[0]@psi
    F=q*om/L; Fx=G.D@F                 # F_r dr = Fx dx ; r F_r = x(1-x) Fx
    rFr=x*om*Fx
    lg=al*(G.I@(x*om*Fx*Fx)); lg=lg-lg[-1]; g=np.exp(lg)   # int r F_r^2 dr = int x(1-x) Fx^2 dx
    W=np.sin(F)**2 if sig else 0*F
    # V = int g(1-2alW) dr ; V = r + v, v' = [g(1-2alW)-1] dr/dx ; integrand finite at scri since O(1/r^2)
    h=g*(1-2*al*W)
    # gb = V/r: write V = h r - int r h_r dr = h r - int (L x/(1-x)) h_x dx
    hx=G.D@h; t=np.empty_like(h); t[:-1]=L*x[:-1]/om[:-1]*hx[:-1]; t[-1]=-L*(G.D[-1]@hx)
    S=G.I@t; gb=h-S*np.append(0,om[1:]/(L*x[1:])); gb[0]=h[0]
    integ=gb*Fx
    if sig:
        # g sin2F/r dr = g sin2F/(x(1-x)) dx
        z=g*np.sin(2*F); zz=np.empty_like(z); zz[1:-1]=z[1:-1]/(x[1:-1]*om[1:-1]); zz[0]=G.D[0]@z; zz[-1]=-(G.D[-1]@z)
        integ=integ-zz
    out=0.5*(gb*rFr+G.I@integ); out[0]=0
    if full: return out,g,gb,F,S[-1]/2      # S -> int r h_r = 2M
    return out
def omega(a,b,G,upto=None):
    f=a*(G.D@b)-b*(G.D@a); return G.w@f if upto is None else f
def run(N,L,al,sig,f0,h1,h2,U,cfl=6.,core=None,out=20,stop=None):
    g=G(N,L); r=np.where(np.isfinite(g.r),g.r,1e6); e=1e-30
    ps=[f0(r)+1j*e*h(r) for h in (h1,h2)]
    flux=0.; u=0.; res=[]; O0=omega(ps[0].imag/e,ps[1].imag/e,g); M0=None; nxt=0
    while True:
        o,gg,gb,F,M=rhs(ps[0],g,al,sig,True)
        if M0 is None: M0=M.real
        if u>=nxt-1e-12:
            a,b=ps[0].imag/e,ps[1].imag/e; Om=omega(a,b,g)
            res.append((u,O0,Om,flux,Om+flux-O0,M.real,gg[0].real,float(min(gb.real)),g,ps[0].real.copy(),a,b)); nxt+=U/out
        if u>=U or not np.isfinite(M) or (stop and stop(gg)): break
        dt=min(cfl*L*2/N**2/max(1.,1.), nxt-u)
        def f(P):
            k=[rhs(p,g,al,sig) for p in P]; x1,x2=P[0].imag[-1]/e,P[1].imag[-1]/e; y1,y2=k[0].imag[-1]/e,k[1].imag[-1]/e
            return k,x1*y2-x2*y1
        k1,q1=f(ps); k2,q2=f([p+dt/2*k for p,k in zip(ps,k1)]); k3,q3=f([p+dt/2*k for p,k in zip(ps,k2)]); k4,q4=f([p+dt*k for p,k in zip(ps,k3)])
        ps=[p+dt/6*(a+2*b+2*c+d) for p,a,b,c,d in zip(ps,k1,k2,k3,k4)]; flux+=dt/6*(q1+2*q2+2*q3+q4); u+=dt
    return res
H1=lambda r: r*np.exp(-(r-0.6)**2)
H2=lambda r: r*np.exp(-(r-1.4)**2/0.8)
def show(tag,res):
    print(tag); print('   u      Omega_u     flux        defect     M         g(centre)  min gb')
    for x in res: print('%6.3f %11.6f %11.6f %10.1e %9.6f %9.2e %9.2e'%(x[0],x[2],x[3],x[4],x[5],x[6],x[7]))
if __name__=='__main__':
    q=lambda A:(lambda r:A*r*r*np.exp(-(r-1)**2))
    for N in (64,128): show('scalar, strong field, dispersal, N=%d'%N,run(N,2.,1.,False,q(.4),H1,H2,14.,cfl=5,out=14))
    show('sigma model, coupling .3, dispersal, N=96',run(96,2.,.3,True,q(.3),lambda r:r*H1(r),lambda r:r*H2(r),4.,cfl=1.5,out=8))
