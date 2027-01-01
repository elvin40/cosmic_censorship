"""Chain with formula axes and weights, own implementation. Flow: ../review_quadratic_cones/flow.py. Cone tests on all grid functions: fast.py (exact in the multiplier; the routine maxexit of ../review_quadratic_chain/lib.py uses a coarse grid of multipliers and gives smaller constants, see muscan.py)."""
from myforms import *; import j3; from j3 import load,segs,sm,Fr,red,un,CA,MOD,TAG; from fast import maxexit,thresh
from scipy.interpolate import UnivariateSpline
NG=dict([('3',300),('4',360),('5C',400),('6A',440),('6B',440),('7b',480)]); FZ=Frozen()
def outer0(f):
    t,x=f['th'],f['x']; k=np.where(t[1:-1]*t[2:]<0)[0]+1
    if not len(k): return 0.
    k=k[-1]; return x[k]-t[k]*(x[k+1]-x[k])/(t[k+1]-t[k])
class Sol:
    """slow variables on a fine time grid, from the background only"""
    def __init__(s,nm,N=None,K=48,smooth=2e-3,nt=193,poly=0,phase=0.):
        s.nm=nm; s.N=N or NG[nm]; b=s.b=load(nm,s.N); s.H=b.H; s.K=K; s.phase=phase; t=b.tf+.75-b.H+np.linspace(0,1,nt)*b.H; s.tau=t-b.tf; F=[b.bg(x/b.H) for x in t]; rc=np.array([f['rc'] for f in F]); z=np.array([outer0(f) for f in F])/rc; g0=np.array([f['rcd']/f['rc'] for f in F]); s.z=z
        lam=[]; df=[]
        for f,q in zip(F,z):
            X=f['x']/f['rc']; hi=.75*q if q>1.2 else 1e9; i=np.where((X>1.9)&(X<max(hi,2.4)))[0]; d=abs(f['th'][i]**2-1)+abs(f['a'][i]-1); j=i[d.argmin()]; lam.append(f['B'][j]/f['x'][j]); df.append(d.min())
        lam=np.array(lam); raw=1-(1-g0)/lam; i0=next(i for i in range(1,nt) if z[i]==0 and g0[i]>0); i1=max(i for i in range(nt) if s.tau[i]<-.15 and z[i]>3.2); r=s.r=slice(i0,i1+1); s.t=s.tau[r]; s.lam=lam[r]; s.raw=raw[r]; s.zr=z[r]; s.rc=rc[r]; s.S=np.r_[0,np.cumsum((s.lam[1:]+s.lam[:-1])/2*np.diff(s.t))]
        if poly: x=2*s.S/s.S[-1]-1; p=np.polynomial.Legendre.fit(x,s.raw,poly); s.g=p(x); s.gp=p.deriv()(x)*2/s.S[-1]
        else: p=UnivariateSpline(s.S,s.raw,k=4,s=len(s.S)*smooth**2); s.g=p(s.S); s.gp=p.derivative()(s.S)
        s.defect=max(df[i0:i1+1])
    def prep(s,mem=1.,off=1.,gmod=None,gpmod=None):
        if gmod: s.g=gmod(s.S)
        if gpmod: s.gp=gpmod(s)
        c=np.maximum(-s.gp,.15/s.H); D=.5*l2(s.g)*np.cbrt(2*-c*dze(s.g)/l2(s.g))**2; gap=(AZ[1]-AZ[0])*D; w=np.gradient(s.S); I=np.r_[0,np.cumsum((gap[1:]+gap[:-1])/2*np.diff(s.S))]
        if mem: E=np.exp(-abs(I[:,None]-I[None])/mem)*(gap*w)[None]; lo,up=np.tril(E),np.triu(E); s.cR=lo@c/lo.sum(1); s.cL=up@c/up.sum(1)
        else: s.cR=s.cL=c
        s.T=I[-1]/(AZ[1]-AZ[0])-I/(AZ[1]-AZ[0])+off*D[-1]; s.gap=gap; s.off=off; return s
    def form(s,tau,endfac=True):
        """g, functions R(X), L(X) at time tau; the coefficients are interpolated in time"""
        ip=lambda q:float(np.interp(tau,s.t,q)); g=ip(s.g); eR,R,_,_=FZ.modes(g,-ip(s.cR)); e,_,L,_=FZ.modes(g,-ip(s.cL)); c=ip(s.cL); k=np.cbrt(-2*c*dze(g)/l2(g)); a=AZ[0]; dl=(le(g)-a*l2(g)/2*k*k-e)/(-c*dze(g)); eta=np.maximum(k*(.5*np.log1p(FZ.X**2)-dl),0)
        if endfac:
            num=(np.exp(-(AZ-AZ[0])*ip(s.T))*APZ[0]/APZ*airy(eta[:,None]-AZ[None])[0]).sum(1); den=airy(eta-a)[0]; i=np.where(eta<1e-6)[0]; q=np.where(eta>1e-6,num/np.where(den==0,1,den),1.); m=int(np.argmax(np.where(eta<6,q,-9))); q[m:]=np.minimum.accumulate(q[m:]); L=L*np.maximum(q,0)
        return g,e,R,L
def prepare(s,S0=.8,te=-2.,floor=1e-3,tail=4.,width=.15,endfac=True,quot=True):
    """frames (weights) and axes at the nodes"""
    b,K=s.b,s.K; tn=.75-b.H+np.arange(K+1)*b.H/K; k0=next(k for k in range(K) if tn[k]>=np.interp(S0,s.S,s.t)-1e-9); k1=max(k for k in range(K) if tn[k]<=te+.07 and tn[k]<=s.t[-1]); s.ks=list(range(k0,k1+1)); s.tn=tn; s.fr={}; s.aL={}; s.aR={}; s.f={}
    for k in s.ks:
        f=b.bg(b.tf/b.H+tn[k]/b.H); X=f['x']/f['rc']; Q=b.C[-1]*f['xs']; g,e,R,L=s.form(tn[k],endfac); ip=lambda q:np.interp(np.arcsinh(2*X),FZ.u,q,right=0.); R,L=np.maximum(ip(R),0),np.maximum(ip(L),0); c=np.maximum(1-f['x'],0); v=np.arcsinh(X); dv=Q/np.sqrt(f['rc']**2+f['x']**2); h=X**2/(1+X*X)
        w=sm(v,dv,np.r_[0,L[1:]/h[1:]],width)/np.maximum(sm(v,dv,R,width),1e-300); w=np.where(X<.1,np.interp(.1,X,w),w)*h*c; i=np.argmin(abs(X-1)); p=X**2*(1+X*X)**(-(tail+2)/2)*c; w=w/w[i]+floor*p/p[i]; G=s.fr[k]=Fr(b,f,w,quot); s.f[k]=f; s.aR[k]=G.ax(R); s.aL[k]=un(G.pr(np.where(G.i,Q*L/np.where(G.i,G.r,1),0)))
    return s
def product(S,ks):
    P=np.eye(len(S[0]))
    for k in ks: P=S[k]@P
    return P
def chain(s,S,U,g0=.4,step=1,Ue=None):
    """constants along the way, back in the first cone, threshold of the window"""
    ks=s.ks[::step]; ks=ks if ks[-1]==s.ks[-1] else ks+[s.ks[-1]]; G=[g0]
    for a,c in zip(ks[:-1],ks[1:]): G.append(maxexit(red(product(S,range(a,c)),s.fr[a],s.fr[c]),U[a],U[c],G[-1],s.fr[a]) if G[-1]>1e-4 else 0.)
    if not hasattr(s,'PW'): s.PW=product(S,list(range(s.ks[-1],s.K))+list(range(s.ks[0])))
    M=red(s.PW,s.fr[ks[-1]],s.fr[ks[0]]); back=maxexit(M,U[ks[-1]],U[ks[0]],G[-1],s.fr[ks[-1]]) if G[-1]>1e-4 else 0.; return np.array(G),back,thresh(M,U[ks[-1]],U[ks[0]],g0,s.fr[ks[-1]])
def true(s,S,n=3):
    """leading direct and adjoint vectors of the half-period map, transported to all nodes (nodal values; L as functional)"""
    K=s.K; T=product(S,range(K)); e,V=np.linalg.eig(T); i=np.argmax(abs(e)); v=V[:,i].real; e2,W_=np.linalg.eig(T.T); l=W_[:,np.argmax(abs(e2))].real; R=[v]; L=[None]*(K+1); L[K]=l
    for k in range(K): q=S[k]@R[-1]; R.append(q/abs(q).max())
    for k in range(K-1,-1,-1): q=S[k].T@L[k+1]; L[k]=q/np.linalg.norm(q)
    return R,L,np.log(abs(e[i]))/s.H
def fn(G,B): return un(G.pr(np.where(G.i,B/np.where(G.i,G.r,1),0)))
