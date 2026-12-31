"""Does the linearized flow preserve the sign of V=dm at fixed (r,phi) (on the threshold background, up to the sign -1 per half echo)?"""
from common import *
rng=np.random.default_rng(0)
for tag in TAGS:
    B,S=bgrun(tag,128,Tend=8.)
    for T in (4.,4.3,4.6,4.9,5.2,5.5):
        P,C,h,R,u,t=hmap(B,S,T,64); o=C.o; w,Ve=np.linalg.eig(P); i=np.argsort(-w.real); y=np.linspace(.02,1,800); sc=lambda v:(lambda z:np.round(y[:-1][z[1:]*z[:-1]<0],2))(o.ev(v,y))
        g=Vof(o,h,R,Ve[:,i[:1]].real)[:,0]; A=bgf(o,h,R)[3]; print(tag,'T %.2f'%t,'zeros of V: growing mode',sc(g),'| shift (A)',sc(A),'| d_r V growing mode',sc(o.D@g),end=' ')
        # random data with V>0: V = r^4-type positive; map V -> dh by solving V=L dh
        L=Vof(o,h,R,np.eye(64)); n=0; k=0
        for _ in range(200):
            c=rng.normal(size=6)/(1+np.arange(6)); q=np.polynomial.chebyshev.chebval(2*o.x-1,c); d=q; v=L@d
            if (v[2:]>0).all() or (v[2:]<0).all(): k+=1; z=L@(P@d); n+=(z[2:]>0).all() or (z[2:]<0).all()
        print('| random data with one sign of V: %d, one sign after half echo: %d'%(k,n),flush=True)
