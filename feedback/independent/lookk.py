"""Resolve the negative values for kc<0: grid convergence of D (absolute, per mean n^2) at the worst label for the stored worst base and its lowest vector (coefficients fixed from N=641)."""
from advk import *
import sys
for l in open('advk.jsonl'):
    o=json.loads(l);kind,kc,sd=o['key'];S={'center':1e-3,'ray':1e-2,'unif':1}[kind];p=np.array(o['p']);Q=PK(kind,641,kc,sd,S);r=Q.ev(p)
    if r is None: print(o['key'],'none');continue
    i=np.where((r[0]>.02)&(r[0]<3),r[1],1e9).argmin();c=Q.last[3][i];x=r[2];print(o['key'],'worst label',Q.v[Q.li[i]],Q.v[Q.lj[i]],'val %.4g'%r[1][i],'x %.4f'%x,'phi range %.3f'%np.ptp(Q.last[4]),'coef',np.round(c/np.abs(c).max(),3))
    t0=None
    for N in (321,641,1281,2561):
        P=PK(kind,N,kc,sd,S);h=P.H(p);h=h/np.abs(h).max();
        if t0 is None: t0=thr(PK(kind,2561,kc,sd,S).v,h if N==2561 else (lambda q:q.H(p)/np.abs(q.H(p)).max())(PK(kind,2561,kc,sd,S)),26)
        for xx in (x,.9):
            H=xx*t0*h;v=P.v;ph=np.r_[H[0,0],np.cumsum((H[0,1:]+H[0,:-1])/2*np.diff(v))/v[1:]];a=abs(kc)**.5;T=np.array([np.ones(N)]+([np.exp(a*(ph-ph.max())),np.exp(-a*(ph-ph.min()))] if kc<0 else [np.cos(a*ph),np.sin(a*ph)])+list(P.bum));n=c@T;n/=np.abs(n).max();X=n+v*np.gradient(n,v,edge_order=2)
            _,K,k=respk(v,H,X[None],kc,P.li,P.lj);print('   N',N,'x %.4f'%xx,'K %.4f'%K[i],'D (max|n|=1)  %.6g'%k[0,i],'| all labels min %.4g'%k[0].min(),'code',_)
