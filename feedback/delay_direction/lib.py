"""Restarted, retuned background plus exact linearized evolution (columns D of delta h at fixed u and r).
Linear equation: d_u dh = gb dh'/2 [transport] + dgb h'/2 [ray] + (g-gb)(dh-dphi)/(2r) [scatter] + (dg-dgb)(h-phi)/(2r) [geom].
A background is stored in bg_<tag>_<N>.npz: start data at T0, tuned amplitude a, u*, cone radius table."""
import sys,json,os,numpy as np
from multiprocessing import Pool
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
FB=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,FB)
from evo import Ops
HERE=os.path.dirname(os.path.abspath(__file__)); DL=3.4453; HE=DL/2; LAM=1/0.37500
class BG:                                           # approximate cone from cone_*.json, used for the first pass
    def __init__(s,tag,N):
        s.tag,s.N,s.o=tag,N,Ops(N); f=f'{HERE}/bg_{tag}_{N}.npz'; s.f=f
        if os.path.exists(f):
            z=np.load(f); s.h0,s.R0,s.u0,s.a,s.us,s.TT,s.lr=z['h0'],float(z['R0']),float(z['u0']),float(z['a']),float(z['us']),z['TT'],z['lr']
    def rc(s,T):                                    # cone radius, continued periodically past the table
        T=np.asarray(T,float); n=np.ceil(np.maximum(T-s.TT[-1],0)/HE); return np.exp(np.interp(T-n*HE,s.TT,s.lr)-n*HE)
def lin(o,h,D,eps):
    b=o.B@h; g=np.exp(o.J@(o.x*b*b)); gb=o.A@g; dh=o.D@h; Bg=o.B@g
    db=o.B@D; dg=g[:,None]*(o.J@(2*(o.x*b)[:,None]*db)); dgb=o.A@dg
    k=0.5*((gb-o.x*gb[-1])*dh+o.x*Bg*b); a=-0.5*gb[-1]
    K=0.5*(gb-o.x*gb[-1])[:,None]*(o.D@D)+0.5*eps[0]*dgb*dh[:,None]+0.5*eps[1]*(o.x*Bg)[:,None]*db+0.5*eps[2]*(o.x*b)[:,None]*(o.B@dg)
    return k,a,K
def march(B,h,R,u,Tend,D=None,eps=(1,1,1),store=5,inject=(),lo=1.4,hi=2.2,trim=True,cf=12.,nl=None):
    """inject: list of (T, column, function r->dh). nl: same but added to the background itself. returns outcome, list of (u,R,h,D)"""
    o=B.o;N=o.N;out=[];n=0;D=np.zeros((N,1)) if D is None else D.copy(); inject=list(inject); nl=list(nl or [])
    T=lambda u:-np.log(max(B.us-u,1e-300)); seen=0
    while True:
        t=T(u)
        if trim and R>hi*B.rc(t):
            y=o.x*lo*B.rc(t)/R; h=o.ev(h,y); D=o.ev(D,y); R=lo*float(B.rc(t))
        for q in [q for q in inject if q[0]<=t]: D[:,q[1]]+=q[2](o.x*R); inject.remove(q)
        for q in [q for q in nl if q[0]<=t]: h=h+q[1](o.x*R); nl.remove(q)
        b,g,gb=o.geo(h); mm=(1-gb/g).max(); seen=max(seen,mm)
        if store and n%store==0: out.append((u,R,h.copy(),D.copy()))
        if not np.isfinite(mm): return 9,out
        if mm>0.9: return 1,out
        if seen>0.3 and mm<0.12: return -1,out
        if t>Tend: return 0,out
        dt=min(cf/N**2,1.2/N/gb[-1])
        k1,a1,K1=lin(o,h,D,eps);k2,a2,K2=lin(o,h+dt/2*k1,D+dt/2*K1,eps);k3,a3,K3=lin(o,h+dt/2*k2,D+dt/2*K2,eps);k4,a4,K4=lin(o,h+dt*k3,D+dt*K3,eps)
        Rn=R*np.exp(dt*(a1+2*a2+2*a3+a4)/6);Rm=R*np.exp(dt*(5*a1+4*(a2+a3)-a4)/24)
        h=h+dt/6*(k1+2*k2+2*k3+k4);D=D+dt/6*(K1+2*K2+2*K3+K4);u+=dt*(R+4*Rm+Rn)/6;R=Rn;n+=1
def _out(q): B,a=q; return march(B,B.h0*(1+a),B.R0,B.u0,40.,store=0)[0]
def ustar(S,k=None):                                # geometric extrapolation from the last clean central extrema
    U=np.array([s[0] for s in S]);p=CubicSpline(U,[s[2][0] for s in S]).derivative()
    v=p(U);ex=np.array([brentq(p,U[i],U[i+1]) for i in range(len(U)-1) if v[i]*v[i+1]<0]); rho=np.exp(-HE)
    return ex,ex[1:]+np.diff(ex)*rho/(1-rho)
def make(tag,N,T0=2.0):
    B=BG(tag,N);z=np.load(f'{FB}/crit_run_{tag}.npz');oo=Ops(z['H'].shape[1]);U=z['u']
    ex=ustar([(u,0,h) for u,h in zip(U,z['H'])])[1]; t,_,_,_=np.array(json.load(open(f'{FB}/cone_{tag}.json'))['1.0'])
    from numpy import log
    exx=ustar([(u,0,h) for u,h in zip(U,z['H'])])[0]; B.us=ex[5]; T=np.linspace(-log(B.us-1.0),-log(B.us-exx[6]),1500)
    B.TT,B.lr=T,-t; j=np.searchsorted(U,B.us-np.exp(-T0)); B.u0=float(U[j]); B.R0=float(1.4*B.rc(-log(B.us-B.u0))); B.h0=oo.ev(z['H'][j],B.o.x*B.R0/z['R'][j])
    for ps in range(2):
        a,b=-1e-3,1e-3
        with Pool(12) as P:
            while b-a>1e-16:
                g=np.linspace(a,b,14)[1:-1]; r=P.map(_out,[(B,q) for q in g],1); i=next((j for j,q in enumerate(r) if q!=-1),len(g))
                a,b=(a if i==0 else g[i-1]),(b if i==len(g) else g[i])
        B.a=a; out,S=march(B,B.h0*(1+a),B.R0,B.u0,40.); e,us=ustar(S); print(tag,N,'pass',ps,'a',a,b,'u* sequence',us,'T of end',-np.log(max(us[4]-S[-1][0],1e-99)))
        print('   T of central extrema',-np.log(us[5]-e[:8]),'diffs',np.diff(-np.log(us[5]-e[:8])))
        B.us=us[5]
        # cone: backward ray from a late time
        Tr=-np.log(B.us-np.array([s[0] for s in S if s[0]<B.us-1e-6])); keep=Tr<11.0; SS=S[:keep.sum()]; Tr=Tr[keep]
        gbs=[B.o.C@B.o.geo(s[2])[2] for s in SS]
        def gb(i,r): return np.cos(np.arccos(np.clip(2*min(r/SS[i][1],1)-1,-1,1))*np.arange(N))@gbs[i]
        r=float(B.rc(Tr[-1])); L=[np.log(r)]
        for i in range(len(SS)-1,0,-1):
            du=SS[i][0]-SS[i-1][0]; k=gb(i,r)/2; r=r+du/2*(k+gb(i-1,r+du*k)/2); L.append(np.log(r))
        L=np.array(L[::-1]); m=Tr<=Tr[-1]-1.6*HE; B.TT,B.lr=Tr[m],L[m]    # drop the part not yet contracted
        print('   r_c/(u*-u) range by half echo',[(round(np.exp(B.lr+B.TT)[(B.TT>q)&(B.TT<=q+HE)].min(),4),round(np.exp(B.lr+B.TT)[(B.TT>q)&(B.TT<=q+HE)].max(),4)) for q in np.arange(2.05,B.TT[-1]-HE,HE)])
    np.savez(B.f,h0=B.h0,R0=B.R0,u0=B.u0,a=B.a,us=B.us,TT=B.TT,lr=B.lr)
if __name__=='__main__':
    import time
    for tag,N in (('200_0.35_3.0',128),('200_0.35_3.0',96),('200_0.6_3.5',128)):
        t0=time.time(); make(tag,N); print('seconds',time.time()-t0,flush=True)
