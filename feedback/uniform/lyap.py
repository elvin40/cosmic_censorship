"""Lyapunov exponents (per unit t=-log r_C) of the linearized flow on an interior given by a periodic central field phi_c(U) of ANY period.
Background: march/slice_ of ../echoing/per.py. Generator: same formulas as ../barrier/gen.py, applied to a block of vectors, QR every ~.5.
Space: W=d_xi(delta h), sup e^{beta xi}|W| type weight, beta=bf*min(<a>/(1-<a>),1); local (essential) rate <a>-beta(1-<a>)."""
import os,sys,json; os.environ.setdefault('VECLIB_MAXIMUM_THREADS','1'); sys.dont_write_bytecode=True
FB=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[FB+'/barrier',FB+'/echoing',FB+'/inequality']
import numpy as np; from gen import Bg,thr; from per import march,slice_,P0; from sim import Grid; from scipy.interpolate import CubicSpline
class B2(Bg):
    def __init__(s,c,P,X=12.,d=.04,L=40.,dr=0.,dT=.06):
        S=march(c,P,L=L,dr=dr); s.ok=S is not None
        if not s.ok: return
        n=S['n']; s.P=s.H=P; s.G=G=Grid(X,d); s.X,s.d=X,d; ii=range(0,n,max(1,round(dT/S['D']))); T,W=[],[]; s.xmin=1e9
        for i in ii:
            q=slice_(S,i,1e-60); T.append(i*S['D']-np.log(q['RC'])); W.append(CubicSpline(q['xi'],q['h'])(np.minimum(G.xi,q['xi'][-1]),1)); s.xmin=min(s.xmin,q['xi'][-1])
        s.RC=np.exp(np.arange(0,n,max(1,round(dT/S['D'])))*S['D']-np.array(T)).max(); s.mu=(1-S['gb']/S['g']).max(); T,W=np.array(T),np.array(W); s.t0=T[0]; assert (np.diff(T)>0).all()
        k=min(8,len(T)-1); s.sp=CubicSpline(np.r_[T[-k:]-P,T,T[:k]+P],np.r_[W[-k:],W,W[:k]]); s.wt=lambda t:s.sp(s.t0+(t-s.t0)%P); s.W=W; s.T_=T
        N=G.N; s.x,s.e=G.x,G.e; x=np.where(G.x>0,G.x,1); s.C=np.vstack([np.zeros(N),np.cumsum(G.I.toarray(),0)]); s.D=G.D.toarray()
        s.E1=(s.C*s.x)/x[:,None]**2; s.E1[0]=0; s.E1[0,0]=.5; q=np.exp(-d); Tl=np.zeros((N,N)); Iw=G.Iw.toarray(); Tl[-1,-1]=1
        for i in range(N-2,-1,-1): Tl[i]=q*Tl[i+1]+Iw[i]
        s.T=Tl; s.xs=x
    def ap(s,c,v,be):
        f=np.exp(-be*s.G.xi)[:,None]; x,e,xs=(z[:,None] for z in (s.x,s.e,s.xs)); c={k:(z[:,None] if np.ndim(z) else z) for k,z in c.items()}; q=s.E1@(f*v); D=s.G.D; thd=x*q
        r=(1-c['rho'])*(D@v-be*v)+(2*c['p']-c['rho'])*v+x**2*(D@c['px'])*q/f
        Gd=s.C@(2*c['tx']*e*thd); lg=s.C@(e*c['g']*Gd)/(xs*c['gb']); lg[0]=0; md=(1+c['m'])*(Gd-lg)/xs; md[0]=0; Rd=s.T@md
        return r+D@(c['th']*(-e*c['gam']*Rd*c['mx']+c['gam']*md)-c['w']*c['gam']*Rd)/f
def lyap(b,k=5,bf=.5,burn=None,cfl=.8,tq=.5,seed=0,maxper=3):
    """returns exponents (last whole period), record of (t, log of growth of leading vector per QR step), <a>, C_E"""
    P=b.P; n=int(np.ceil(P/(cfl*b.d))); dt=P/n; co=[b.co(b.t0+j*dt/2) for j in range(2*n)]; a=np.mean([c['a'] for c in co]); be=bf*min(a/(1-a),1.)
    lg=np.log(np.array([c['gam'] for c in co])); dlg=(np.roll(lg,-1,0)-np.roll(lg,1,0))/dt; CE=np.mean([(1+c['m']+g).max()/2 for c,g in zip(co,dlg)])
    Y=np.linalg.qr(np.random.default_rng(seed).normal(size=(b.G.N,k))*np.exp(-.5*b.G.xi)[:,None])[0]; per=max(1,int(np.ceil((burn or 8.)/P)))+1; per=min(max(per,2),max(maxper,int(np.ceil(10/P))+1)); kq=max(1,int(tq/dt)); out=[]
    for m in range(per):
        rec=[]; lt=0
        for j in range(n):
            c0,c1,c2=co[2*j],co[2*j+1],co[(2*j+2)%(2*n)]; k1=b.ap(c0,Y,be); k2=b.ap(c1,Y+dt/2*k1,be); k3=b.ap(c1,Y+dt/2*k2,be); k4=b.ap(c2,Y+dt*k3,be); Y=Y+dt/6*(k1+2*k2+2*k3+k4)
            if (j+1)%kq==0 or j==n-1: Y,R=np.linalg.qr(Y); rec.append(np.r_[(j+1)*dt,np.log(np.abs(np.diag(R)))])
        rec=np.array(rec); out.append(rec[:,1:].sum(0)/P)
    return out[-1],rec,dict(a=a,CE=CE,beta=be,ess=a-be*(1-a),prev=out[-2][:3].tolist())
def winmin(rec,P,T):
    """min over windows of length >=T (cyclic) of the mean growth rate of the leading vector"""
    t=np.r_[0,rec[:,0],rec[:,0]+P]; s=np.r_[0,np.cumsum(np.r_[rec[:,1],rec[:,1]])]; m=len(rec); r=[]
    for i in range(m): j=np.searchsorted(t,t[i]+T-1e-9); r.append((s[j]-s[i])/(t[j]-t[i]) if j<len(t) else np.nan)
    return float(np.nanmin(r))
def run(name,c,P,dr=0.,d=.04,X=12.,L=40.,bf=.5,**k):
    b=B2(c,P,X=X,d=d,L=L,dr=dr)
    if not b.ok: return dict(name=name,P=P,ok=False)
    r,rec,q=lyap(b,bf=bf,**k); M=(np.max(c)-np.min(c))/2
    return dict(name=name,P=round(P,4),d=d,ok=True,M=round(float(M),4),RC=round(float(b.RC),3),mu=round(float(b.mu),4),xmin=round(float(b.xmin),1),r=np.round(r,4).tolist(),win={str(T):round(winmin(rec,P,T),3) for T in (1.72,3.45,6.9) if T<=P*1.01},**{k:(round(float(v),4) if np.ndim(v)==0 else np.round(v,3).tolist()) for k,v in q.items()})
