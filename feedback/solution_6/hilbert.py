"""Projective diameter (Hilbert metric of the cone K^=(0,2.2,-1,4) of CONE_LONG_PERIOD, modulo the shift) of the image of K^ under the half-period map sigma S, or under k steps.
Constraint functionals f: N^ (or N^-m JN^), M JN^-N^ on x>=x0, be(x/x0)e-N^, N^-al(x/x0)e on x<x0. Delta=max_{f,g} log[ sup_{K}(f/g)(TP) * sup_K (g/f)(TP) ], one linear program for each sup.
1) range [lo,hi] of f/q0, q0=JN^(1), for a sample of f: Delta<=2 max log(hi/lo)+..., 2) exact value over all pairs of the worst functionals and a coarse sample. usage: hilbert.py state delta kap k [nsample]"""
import os,sys; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+'/../cone_long_period']; import json; from quot import *
D0=D+'/../cone_long_period'; CONE=(0.,2.2,-1.,4.)
def setup(nm,d,kap,K=CONE,p=1.):
    c=QN(nm,[d]); x0=kap*c.rc(c.t0[d]); c.setx(d,x0); m,M,al,be=K; X,ix=c.X,c.ix; wc=((X[X<x0]/x0)**p)[:,None]; P=c.po[:,ix]*X; T=c.f[d]['N']; f=T@P; j=c.J@f; e0=c.s.o.ev(np.array([x0]))[0]; e=e0@j; t=f[ix]; jj=j[ix]; o=X>=x0
    A=np.vstack([(t[o]-m*jj[o])/X[o][:,None],(M*jj[o]-t[o])/X[o][:,None],be*wc*e-t[~o],t[~o]-al*wc*e]); A/=abs(A).max(1)[:,None]; return c,x0,P,A,T,f,e0
def funcs(c,T2,e0,x0,K=CONE,p=1.,xs=None):
    """rows: constraint functionals at the points xs (nodes and midpoints) applied to T2=N^ of the image"""
    m,M,al,be=K; ev=c.ev; J2=c.J@T2; a,b=ev@T2,ev@J2; o=c.xs>=x0; w=((c.xs[~o]/x0)**p)[:,None]; e=e0@J2; x=c.xs; return np.vstack([(a-m*b)[o]/x[o][:,None],(M*b-a)[o]/x[o][:,None],be*e-a[~o]/w,a[~o]/w-al*e]),np.r_[x[o],x[o],x[~o],x[~o]],np.r_[0*x[o],0*x[o]+1,0*x[~o]+2,0*x[~o]+3]
def LP(A):
    z=np.zeros(len(A))
    def sup(f,g):                                                     # sup f/g over the cone, g>0
        a,b=abs(f).max(),abs(g).max(); r=linprog(-f/a,A_ub=-A,b_ub=z,A_eq=(g/b)[None],b_eq=[1.],bounds=(-1e7,1e7),method='highs'); return -r.fun*a/b if r.status==0 else np.inf if r.status==3 else np.nan
    return sup
def diam(c,F,x,ty,q0,A,ns=40,verb=True):
    sup=LP(A); idx=np.unique(np.concatenate([np.where(ty==t)[0][np.unique(np.linspace(0,(ty==t).sum()-1,ns//4 if t in(2,3) else ns//3).astype(int))] for t in range(4) if (ty==t).any()])); hi=np.array([sup(F[i],q0) for i in idx]); lo=np.array([1/sup(q0,F[i]) if (s:=sup(-F[i],q0))<0 else -s for i in idx]); r=np.where(lo>0,np.log(hi/np.where(lo>0,lo,1)),np.inf)
    if not np.isfinite(r).all(): return dict(D=np.inf,bad=[(int(ty[i]),float(x[i]),float(l)) for i,l in zip(idx,lo) if not l>0][:5])
    w=idx[np.argsort(-r)[:8]]; best=0; at=None                        # exact pairs: the 8 worst against the sample
    for i in w:
        for k in idx[::2]:
            v=np.log(sup(F[i],F[k])*sup(F[k],F[i])) if i!=k else 0.
            if v>best: best,at=v,(int(ty[i]),float(x[i]),int(ty[k]),float(x[k]))
    return dict(D=float(best),up=float(2*np.sort(r)[-1]),at=at,rmax=float(r.max()),n=len(idx))
if __name__=='__main__':
    nm,d,kap,k=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); ns=int(sys.argv[5]) if len(sys.argv)>5 else 40; c,x0,P,A,T,f0,e0=setup(nm,d,kap); Q=np.linalg.matrix_power(c.S[d],k); T2=T@Q@P; F,x,ty=funcs(c,T2,e0,x0); r=diam(c,F,x,ty,c.mean@T2,A,ns); w=abs(c.w); gap=(w[1]/w[0])**k
    print('%-4s shift %.2f factor %.2f steps %d H %.3f x0 %.5f | '%(nm,d,kap,k,c.H,x0)+('Delta %.4f (upper bound over the sample %.4f) tanh(Delta/4) %.4f at (type,x;type,x) %s'%(r['D'],r['up'],np.tanh(r['D']/4),np.round(r['at'],4)) if np.isfinite(r['D']) else 'Delta infinite or image outside: %s'%r['bad'])+' | |z2/z1| %.5f, rates %s'%(gap,fmt(c.w[:3],c.H)),flush=True)
