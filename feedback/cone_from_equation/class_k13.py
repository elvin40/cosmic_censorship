"""Theorem 3 on K=1/3: k>=c0 x w; positivity in the label of the center; ratio inf p/sup p of images of p>=0 with sup p<=A int p; leading rates. Second value K=0.34 (finite regularity at C) for the kernel only."""
import sys; sys.path[:0]=['../ladder']; import numpy as np, full; from scipy.linalg import expm; from kernel import *
for K in (1/3,.334,.336,.34):
    x,th,a,B,sg=selfsim(K); j=np.r_[np.arange(0,len(x)-1,8)]; X=[f[j] for f in (x,th,a,B,sg)]; k=kern(*X)[0]; print('K %.4f min k/(x w) %+.4f'%(K,np.nanmin(k/X[0][:,None]**2)))
x,th,a,B,sg=selfsim(1/3); 
for nx in ((6,10),(9,12)):
    o=full.S(9,nx[0],nx[1],.3,X1=1.); y=o.x; hx=sg/x; P=np.polynomial.Chebyshev.fit(np.r_[0,x[:-5]],np.r_[1/np.sqrt(3)/1.,hx[:-5]] if 0 else np.r_[hx[0],hx[:-5]],24,domain=[0,1]); h=P.integ()(y); h=h-h[0]
    f,J=o.rhs(h[None],True); t,G,Bb=o.fields(h[None]); t,G,Bb=t[0],G[0],Bb[0]; al=G/Bb-1; n=len(y); Ga=o.I@((2*t*o.xi)[:,None]*(np.eye(n)-o.A)); m=Ga-(o.A@(G[:,None]*Ga))/Bb[:,None]; b1=o.I[-1]@(((1+al)*o.xi)[:,None]*m); V=f[0]+y*(o.D@h); Jc=J[0]+np.outer(V,b1)
    w=np.linalg.eigvals(Jc[1:,1:]-Jc[:1,1:]); w=w[np.argsort(-w.real)]; print('nx',n,'h_t spread %.1e'%np.ptp(f[0]),'rates at fixed central time',np.round(w[:4],4),'min V_x %.3f max %.3f'%((o.D@V).min(),(o.D@V).max()))
    I=o.I; yy=np.linspace(0,1,801); E=o.ev(yy)
    for T in (2.,4.,8.,12.):
        S=expm(T*Jc); r=[]
        for c0 in np.linspace(.0,1.,21):                       # smooth bumps of p, width .08
            p=np.exp(-((y-c0)/.08)**2); q=E@(o.D@(S@(I@p))); r.append(q.min()/q.max())
        print('  T %4.1f inf p/sup p over images of bumps (width .08, centers 0..1): min %.4f'%(T,min(r)))
