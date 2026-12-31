"""Order of K under the shift of the singular ray, on an exact echoing solution (interior p<=q<0).
Rays: dx/dt=x-B, dK/dt=(G-B)/x. Label of a ray p=-(1-x)*r_C/lambda_C at early time; all rays start on one cone t=0 at x=1-e, so p=-e there (error O(e)).
Arrival gives t=T(p). S(p,q)=|p|*(d_p+d_q)K*(p,q). Order of K along a line with this singular point needs S>=0 for all p<=q<0.
Also concavity of F=exp(-K) along the diagonal at p=q: F_c.   args: n [N rays] [dt]"""
import sys,numpy as np
from scipy.interpolate import RectBivariateSpline,CubicSpline
n=int(sys.argv[1]);NR=int(sys.argv[2]) if len(sys.argv)>2 else 600;dt=float(sys.argv[3]) if len(sys.argv)>3 else 1e-3;e0=float(sys.argv[4]) if len(sys.argv)>4 else 1e-5
z=np.load('out/sol%d.npz'%n);H=float(z['H']);ts=z['ts']*H;x=z['x'];h,ph,G,B=z['f'];o=np.argsort(ts%H);T0=(ts%H)[o]
per=np.concatenate([T0-H,T0,T0+H]);S=lambda f:RectBivariateSpline(per,x,np.vstack([f[o]]*3),kx=3,ky=3)
sB=S(B);sG=S(G);a=CubicSpline(np.r_[T0,T0[0]+H],np.r_[(G/B-1)[o,-1],(G/B-1)[o[0],-1]],bc_type='periodic');am=a.integrate(0,H)/H;be=am/(1-am);W=(1-am)*H
L=np.linspace(0,3*W,NR);X=1-e0*np.exp(-L);K=0*X;t=0.;TA=np.full(NR,np.nan);KA=TA.copy();XX=[];KK=[];TT=[]
def f(t,X):
    c=np.clip(X,0,1);b=sB.ev(np.full_like(X,t%H),c);g=sG.ev(np.full_like(X,t%H),c);return X-b,np.where(X>1e-9,(g-b)/np.maximum(X,1e-9),0)
while np.isnan(TA).any():
    al=np.isnan(TA);k1,l1=f(t,X);k2,l2=f(t+dt/2,X+dt/2*k1);k3,l3=f(t+dt/2,X+dt/2*k2);k4,l4=f(t+dt,X+dt*k3);Xn=X+dt/6*(k1+2*k2+2*k3+k4);Kn=K+dt/6*(l1+2*l2+2*l3+l4)
    XX.append(np.where(al,X,np.nan));KK.append(np.where(al,K,np.nan));TT.append(t)
    c=al&(Xn<=0);fr=X[c]/(X[c]-Xn[c]);TA[c]=t+fr*dt;KA[c]=K[c]+fr*(Kn[c]-K[c]);X=np.where(al,Xn,X);K=np.where(al,Kn,K);t+=dt
    if t>200: break
XX=np.array(XX);KK=np.array(KK);TT=np.array(TT)
print('n',n,'H %.6f <a> %.6f beta %.4f log-period of |p| %.4f'%(H,am,be,W),'check: T shift per period %.6f, K shift %.6f (exact %.6f)'%(np.interp(W+L[NR//2],L,TA)-TA[NR//2],np.interp(W+L[NR//2],L,KA)-KA[NR//2],am*H))
s=np.gradient(KA,L)   # = |p| dK_c/dp
i0=NR//2;w=slice(i0,int(i0+W/L[1])+1);print('diagonal p=q: S=|p|dK_c/dp min %.4f max %.4f mean %.4f (beta)'%(s[w].min(),s[w].max(),s[w].mean()),'share of period with S<0: %.3f'%np.mean(s[w]<0))
F=np.exp(-KA+be*L);p=-np.exp(-L);g=np.gradient(np.exp(-KA),p);gg=np.gradient(g,p)*np.abs(p)**2/np.exp(-KA);print('diagonal: p^2 F\'\'/F max %.4f min %.4f (concavity needs <=0)'%(gg[w].max(),gg[w].min()))
Tp=np.gradient(TA,L);best=[];res=[]
for i in range(i0,int(i0+W/L[1])+1,max(1,NR//300)):
    j=np.arange(i+2,NR-1);tt=TA[i];m=int(tt/dt);fr=tt/dt-m
    if m+1>=len(TT): break
    x1=XX[m]*(1-fr)+XX[m+1]*fr;k1=KK[m]*(1-fr)+KK[m+1]*fr;kq=np.gradient(k1,L)    # |q| dK/dq
    kt=f(tt,x1)[1];sg=(kt*Tp[i]+kq*np.exp(-L[i]+L))[j];x1=x1[j]                      # |p|K_p + |p|K_q
    ok=np.isfinite(sg);q=np.exp(L[i]-L[j]);
    res+=[(sg[u],L[i],tt%H/H,q[u],x1[u]) for u in np.flatnonzero(ok&(q>.02))]
res=np.array(res);b=res[res[:,0].argmin()];print('interior: min S %.4f at t/H %.3f |q|/|p| %.3f x %.3f;  max S %.3f; share of (p,q) with S<0 %.3f'%(b[0],b[2],b[3],b[4],res[:,0].max(),np.mean(res[:,0]<0)))
np.savez('out/diag%d.npz'%n,L=L,TA=TA,KA=KA,s=s,res=res,W=W)
