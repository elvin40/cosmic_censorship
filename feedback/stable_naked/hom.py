"""Self-similar solutions of gravity + map with target dF^2 + lam sin(F)^2 dOmega^2 (hedgehog):
 Box F = lam sin(2F)/r^2, mass source 2 al lam sin(F)^2. lam=1: Einstein-SU(2) sigma model; lam=0: massless scalar field phi=sqrt(al) F. lam=l(l+1)/2.
x=log(rho), '=d/dx, C at x=0, z=rho e^{-E}/A, E'=al(g^2+z^2 q^2), g=F', q=F_tau+F'.
Collocation: Chebyshev elements on [-X,0], F(-X)=eps, regular center data at -X, X unknown."""
import os; os.environ.setdefault('OMP_NUM_THREADS','4')
import numpy as np,sys,json
from numpy.polynomial import chebyshev as Ch
from scipy.integrate import solve_ivp
EPS=1e-4
class Grid:
    def __init__(s,ne,m=12):
        s.ne,s.m=ne,m; c=-np.cos(np.pi*np.arange(m)/(m-1)); V=Ch.chebvander(c,m-1); dV=np.array([Ch.chebval(c,Ch.chebder(e)) if j else 0*c for j,e in enumerate(np.eye(m))]).T; d=dV@np.linalg.inv(V)
        s.c=c; s.N=ne*m; s.s=np.concatenate([(k+(c+1)/2)/ne for k in range(ne)]); s.D=np.kron(np.eye(ne),d*2*ne)   # d/ds, s in [0,1]
        s.first=np.arange(ne)*m
def ev(g,f,snew):
    """interpolate nodal values f (last axis) of grid g to snew"""
    k=np.minimum((snew*g.ne).astype(int),g.ne-1); c=2*(snew*g.ne-k)-1; Vi=np.linalg.inv(Ch.chebvander(g.c,g.m-1)); co=(f.reshape(-1,g.ne,g.m)@Vi.T); T=Ch.chebvander(c,g.m-1); return np.einsum('fnm,nm->fn',co[:,k,:],T)
el=lambda lam:(-1+np.sqrt(1+8*lam))/2
def bres(F,g,A,L,Fx,gx,Ax,Lx,al,lam):
    z2=np.exp(2*L); return [Fx-g,(1-z2)*(gx+g-al*g**3*(1+z2))-lam*np.sin(2*F)/A,Ax+2*al*A*g*g,Lx-1-al*(1-z2)*g*g]
def system(G,v,al,lam):
    """residual and Jacobian w.r.t. (F,g,A,L,X); last column of J2 = d/dlam, d/dal"""
    N=G.N; Y=v[:4*N].reshape(4,N); X=v[4*N]; Yx=(G.D@Y.T).T/X; a=np.vstack([Y,Yx]); r0=np.array(bres(*a,al,lam)); R=np.zeros((4,N)); J=np.zeros((4*N+1,4*N+1)); Jl=np.zeros((4*N+1,2)); R[:]=r0; h=1e-30
    for k in range(8):
        b=a.astype(complex); b[k]+=1j*h; c=np.array(bres(*b,al,lam)).imag/h
        for e in range(4):
            B=np.diag(c[e]) if k<4 else c[e][:,None]*G.D/X
            J[e*N:e*N+N,(k%4)*N:(k%4)*N+N]+=B
            if k>=4: J[e*N:e*N+N,4*N]-=c[e]*Yx[k-4]/X
    for j,(q,w) in enumerate(((al,lam+1j*h),(al+1j*h,lam))): Jl[:4*N,j]=(np.array(bres(*a.astype(complex),q,w)).imag/h).ravel()
    R=np.r_[R.ravel(),0.]; f=G.first; 
    def row(i,val,cols,dl=(0,0)): R[i]=val; J[i]=0; Jl[i]=dl; [J[i].__setitem__(c,w) for c,w in cols]
    F,g,A,L=Y; l=el(lam); dl_=2/np.sqrt(1+8*lam)
    kr=N+G.first[-1]; keep=R[kr],J[kr].copy(),Jl[kr].copy()
    for e in range(4):                                     # continuity replaces the equation at the first node of each element
        for i in f[1:]: row(e*N+i,Y[e,i]-Y[e,i-1],[(e*N+i,1),(e*N+i-1,-1)])
    row(0,F[0]-EPS,[(0,1)]); row(N,g[0]-l*F[0],[(N,1),(0,-l)],(-dl_*F[0],0)); row(2*N,A[0]-1+al*l*F[0]**2,[(2*N,1),(0,2*al*l*F[0])],(al*dl_*F[0]**2,l*F[0]**2)); row(3*N,L[-1],[(4*N-1,1)]); 
    R[4*N],J[4*N],Jl[4*N]=keep                              # in the last element the g equation is kept at all nodes (degenerate at C: it carries the smoothness condition)
    return R,J,Jl
def newton(G,v,al,lam,it=30,tol=1e-10):
    for i in range(it):
        R,J,_=system(G,v,al,lam); d=np.linalg.solve(J,-R); s=min(1,2/abs(d[:-1]).max()); v=v+s*d
        if abs(d[:-1]).max()<tol: return v
        if not np.isfinite(d).all() or abs(d).max()>1e6: break
    if abs(d[:-1]).max()<1e-6: return v       # near lam* the central slope is ill-conditioned
    raise RuntimeError('newton %.1e'%abs(d).max())
def regrid(G,v,G2): N=G.N; return np.r_[ev(G,v[:4*N].reshape(4,N),G2.s).ravel(),v[4*N]]
# ---- perturbations e^{mu tau}
def pres(d,b,mu,al,lam):
    """d=(f,g1,A1,E1,fx,gx1,A1x,E1x) tangent, b=(F,g,A,L,gx). Residuals linear in d (complex step in h)"""
    h=1e-30; F,g,A,L,gx=b; f,g1,A1,E1,fx,gx1,A1x,E1x=d
    F_,g_,A_,q,qt,zt,z2,gx_,Ftx=F+1j*h*f,g+1j*h*g1,A+1j*h*A1,g+1j*h*(mu*f+g1),1j*h*(mu*mu*f+mu*g1),1j*h*mu*(-E1-A1/A),np.exp(2*L)*(1+2j*h*(-E1-A1/A)),gx+1j*h*gx1,1j*h*mu*fx
    be=2*al*lam; b_=(1-be*np.sin(F_)**2)/A_-1; e=g_**2+z2*q*q
    return [fx-g1,(z2*(zt*q+qt+(1-b_)*q+Ftx+gx_)-(g_*(1+b_)+gx_-lam*np.sin(2*F_)/A_)).imag/h,A1x-(1-A_-be*np.sin(F_)**2-al*A_*e).imag/h,E1x-(al*e).imag/h]
def pmats(G,v,al,lam):
    N=G.N; F,g,A,L=v[:4*N].reshape(4,N); X=v[4*N]; Dx=G.D/X; b=(F,g,A,L,Dx@g); l=el(lam); C={}
    for mu in (0.,1.,-1.):
        M=np.zeros((4*N,4*N))
        for k in range(8):
            d=np.zeros((8,N)); d[k]=1; c=pres(d,b,mu,al,lam)
            for e in range(4): M[e*N:e*N+N,(k%4)*N:(k%4)*N+N]+=np.diag(c[e]*np.ones(N)) if k<4 else (c[e]*np.ones(N))[:,None]*Dx
        C[mu]=M
    M0=C[0.]; M2=(C[1.]+C[-1.])/2-M0; M1=(C[1.]-C[-1.])/2
    kr=N+G.first[-1]; keep=[M[kr].copy() for M in (M0,M1,M2)]
    def row(i,cols):
        for M in (M0,M1,M2): M[i]=0
        for c,w in cols: M0[i,c]=w
    for e in range(4):
        for i in G.first[1:]: row(e*N+i,[(e*N+i,1),(e*N+i-1,-1)])
    row(0,[(N,1),(0,-l)]); row(2*N,[(2*N,1),(0,2*al*l*F[0])]); row(3*N,[(3*N,1),(0,-al*l*F[0])])
    for M,k in zip((M0,M1,M2),keep): M[N]=k      # smoothness at C, as in system()
    return M0,M1,M2
def edet(Ms,mu):
    M=Ms[0]+mu*Ms[1]+mu*mu*Ms[2]; s=np.abs(Ms[0]).max(1)+np.abs(Ms[1]).max(1)+np.abs(Ms[2]).max(1); return np.linalg.slogdet(M/s[:,None])
def winding(Ms,box,n=60):
    """zeros of det in the box (re0,re1,im) by the argument, symmetric about the real axis"""
    a,b,h=box; P=np.r_[a+1j*np.linspace(0,-h,n),np.linspace(a,b,n)[1:]-1j*h,b+1j*np.linspace(-h,0,n)[1:]]; 
    t=[edet(Ms,m)[0] for m in P]; d=np.angle(np.array(t[1:])/np.array(t[:-1])); return 2*d.sum()/(2*np.pi),abs(d).max()
def realroots(Ms,a,b,n=60):
    from scipy.optimize import brentq
    mu=np.linspace(a,b,n); S=[edet(Ms,m) for m in mu]; ref=max(s[1] for s in S); f=lambda m:(lambda q:q[0].real*np.exp(q[1]-ref))(edet(Ms,m)); return [brentq(f,mu[i],mu[i+1],xtol=1e-10) for i in range(n-1) if S[i][0]*S[i+1][0]<0]
def eigs(Ms,nshow=8):
    """all rates by QZ of the linearised quadratic pencil (only the f rows carry mu^2)"""
    from scipy.linalg import eig
    n=len(Ms[0]); N=n//4; Z=np.zeros; A=np.block([[Ms[0],Z((n,N))],[Z((N,n)),np.eye(N)]]); B=np.block([[-Ms[1],-Ms[2][:,:N]],[np.c_[np.eye(N),Z((N,n-N))],Z((N,N))]]); w=eig(A,B,right=False); w=w[np.isfinite(w)]; return w
def exterior(b,al,lam):
    be=2*al*lam; f=lambda x,y:[-1+al*(1-y[0]**2)*(y[3]/y[1])**2,-2*al*y[0]*y[3]**2/y[1],y[3]/y[1],lam*np.sin(2*y[2])/(y[0]**2-1)]
    e=1e-6; A0=1-be; e1=lambda x,y:y[0]+1-1e-5; e2=lambda x,y:y[1]-1e-3*A0; e1.terminal=e2.terminal=True
    q=solve_ivp(f,[e,200],[1-e,A0-2*al*A0*b*b*e,np.pi/2+b*e,A0*b+lam*b*e],rtol=1e-11,atol=1e-14,events=[e1,e2],method='DOP853'); return ('naked' if len(q.t_events[0]) else 'trapped' if len(q.t_events[1]) else '?'),float(q.t[-1]),float(q.y[1].min())
def flat_start(G,X=None,n=0):
    X=X or -np.log(EPS/2); x=-X*(1-G.s); r=np.exp(x); return np.r_[2*np.arctan(r),2*r/(1+r*r),0*r+1,x,X]
if __name__=='__main__':
    for ne,m in ((8,10),(10,14)):
        G=Grid(ne,m); v=newton(G,flat_start(G),0.,1.); N=G.N; print('flat: X',v[-1]+np.log(EPS/2),'g_C',v[2*N-1],'F_C-pi/2',v[N-1]-np.pi/2)
        for al in (0.,.03,.068,.07,.15):
            v=newton(G,v,al,1.); Ms=pmats(G,v,al,1.); print(al,'g_C %.7f'%v[2*N-1],exterior(v[2*N-1],al,1.),'real rates',np.round(realroots(Ms,-1.2,8.,100),5),'winding Re>-.3,|Im|<30',winding(Ms,(-.3,9.,30.),150),flush=True)
