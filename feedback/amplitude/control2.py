"""(1+eps)*data of the exact K=1/3 interior: does K_c(y) return to 0.5 log 1/(V'-y)+const? s, V(s), const, scatter at two resolutions"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../exit_echo',D+'/../refcode']
import numpy as np, ss_spectrum as S, ref
from numpy.polynomial import chebyshev as C
from scipy.optimize import brentq,minimize_scalar
H,k,o,_,_=S.solve(3**-.5,52); x=o[0]; gb=S.fields(H,o)[3]; p=C.Chebyshev.fit(x,H,30); q=C.Chebyshev.fit(x,gb,30); xc=brentq(lambda z:q(z)/2-z,.8*x[-1],x[-1])
for s in (.95,.98,1.,1.02,1.05):
    V=1.
    for N in (801,1601):
        v,vp=ref.clus(1.03,N,V,1e-6,.8)
        for it in range(3):
            A,E,Cc,T,last,m=ref.go(v,vp,s*p(v*xc)[None],store=0,jump=.7); y=v[::2]; K=ref.Klog(E,vp[::2])[0]; g=np.isfinite(K)&(y<=v[last])&(y>0)&(E[0]!=0); yy,KK=y[g],K[g]; ym=yy[-1]
            def f(V):
                w=(V-yy>1e-4)&(V-yy<3e-3); return np.std(KK[w]+.5*np.log(V-yy[w]))
            V=minimize_scalar(f,bounds=(ym,ym+3e-4),method='bounded',options=dict(xatol=1e-12)).x; v,vp=ref.clus(1.03,N,V,1e-6,.8)
        e=[1e-2,3e-3,1e-3,3e-4]; print('s',s,'N',N,'V(s) %.7f'%V,'K+log(V-y)/2 at V-y=',e,np.round([np.interp(V-z,yy,KK)+.5*np.log(z) for z in e],4),flush=True)
