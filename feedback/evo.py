"""Nonlinear spherically symmetric Einstein-scalar evolution, Ric = 2 dphi dphi, Bondi/Goldwirth-Piran form.
u = proper time at the center; h = d_r(r phi); phi = (1/r) int h; theta = h - phi; g = exp(int theta^2/r dr) = e^{nu+lam};
gb = (1/r) int g = e^{nu-lam}; 1-mu = gb/g; ingoing rays dr/du = -gb/2; d_u h|_r = gb h'/2 + (g-gb)(h-phi)/(2r).
Domain 0<=r<=R(u), R = one ingoing ray, x=r/R, Chebyshev collocation: no boundary condition is needed at either end."""
import numpy as np, mpmath as mp, os
mp.mp.dps=40; np.seterr(all='ignore')
class Ops:
    def __init__(s,N):
        f=os.path.join(os.path.dirname(os.path.abspath(__file__)),f'ops_{N}.npz'); s.N=N
        j=np.arange(N); s.x=x=0.5*(1-np.cos(np.pi*j/(N-1)))
        c=np.ones(N); c[0]=c[-1]=2
        s.C=np.array([[2/(N-1)/c[n]/c[i]*np.cos(n*np.pi*(N-1-i)/(N-1)) for i in range(N)] for n in range(N)])  # values->coeffs
        if not os.path.exists(f):
            X=[mp.sin(mp.pi*i/(2*(N-1)))**2 for i in range(N)]
            def T(n,y): return mp.cos(n*mp.acos(2*y-1))
            def I(n,y):                      # int_0^y T*_n
                if n==0: return y
                if n==1: return y*y-y
                F=lambda y:(T(n+1,y)/(n+1)-T(n-1,y)/(n-1))/4
                return F(y)-F(mp.mpf(0))
            A=np.zeros((N,N));B=A.copy()
            for n in range(N):
                sg=(-1)**n
                A[0,n]=sg; B[0,n]=-sg*n*n      # T*_n'(0)/2 = (-1)^(n+1) n^2
                for i in range(1,N):
                    a=I(n,X[i])/X[i]; A[i,n]=a; B[i,n]=(T(n,X[i])-a)/X[i]
            np.savez(f,A=A,B=B)
        z=np.load(f); s.A=z['A']@s.C; s.B=z['B']@s.C
        s.J=np.diag(x)@s.A                   # int_0^x
        D=np.zeros((N,N))
        for n in range(N):
            for m in range(n-1,-1,-2): D[m,n]=4*n/(2 if m==0 else 1)
        V=np.cos(np.outer(np.arccos(np.clip(2*x-1,-1,1)),j)); s.D=V@D@s.C
    def ev(s,f,y): return np.cos(np.outer(np.arccos(np.clip(2*np.atleast_1d(y)-1,-1,1)),np.arange(s.N)))@(s.C@f)
    def geo(s,h):
        b=s.B@h; g=np.exp(s.J@(s.x*b*b)); return b,g,s.A@g
    def rhs(s,h):                            # d/dtau, dtau = du/R
        b,g,gb=s.geo(h); return 0.5*((gb-s.x*gb[-1])*(s.D@h)+s.x*(s.B@g)*b), -0.5*gb[-1]
def step(o,h,R,dt):
    k1,a1=o.rhs(h);k2,a2=o.rhs(h+dt/2*k1);k3,a3=o.rhs(h+dt/2*k2);k4,a4=o.rhs(h+dt*k3)
    Rn=R*np.exp(dt*(a1+2*a2+2*a3+a4)/6); Rm=R*np.exp(dt*(5*a1+4*(a2+a3)-a4)/24)   # log R at half step, quadratic interpolation
    return h+dt/6*(k1+2*k2+2*k3+k4),Rn,dt*(R+4*Rm+Rn)/6
def evolve(o,h,R0,umax=1e9,tol=1e-7,mumax=0.9,store=0,Tmax=60,mumin=0.02,u=0.):
    """returns outcome (+1 collapse, -1 dispersal, 0 stopped, 9 failure), log array (u,R,max mu,phi_c,mu(R),gb(R)), snapshots.
    Trimming: when the last Chebyshev coefficients of h exceed tol, restrict to an inner ingoing ray (R -> 0.85 R)."""
    N=o.N; R=R0;n=0;L=[];S=[];seen=0
    while True:
        if n%20==0:
            for _ in range(30):
                c=np.abs(o.C@h)
                if not c[-6:].max()>tol*c.max(): break
                h=o.ev(h,o.x*0.85); R*=0.85
            b,g,gb=o.geo(h); mu=1-gb/g; mm=mu.max(); dt=min(12./N**2,1.2/N/gb[-1])
            L.append((u,R,mm,h[0],mu[-1],gb[-1]))
            if store and n%store==0: S.append((u,R,h.copy()))
            seen=max(seen,mm)
            if not np.isfinite(mm): return 9,np.array(L),S
            if mm>mumax: return 1,np.array(L),S
            if mm<mumin or (seen>0.3 and mm<0.12): return -1,np.array(L),S
            if u>umax or R<R0*np.exp(-Tmax): return 0,np.array(L),S
        h,R,du=step(o,h,R,dt); u+=du; n+=1
def gauss(r,p,r0=1.0,w=0.35):
    e=np.exp(-((r-r0)/w)**2); return p*(3*r*r-2*r**3*(r-r0)/w**2)*e     # phi=p r^2 exp(-((r-r0)/w)^2)
