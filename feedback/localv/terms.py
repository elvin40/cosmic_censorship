"""(a) constant a* of the first cone. (b) terms of the identity (3.1) for the counterexample P, A=r(1-lambda). (c) is 2SS''(1-S/(v-y))-S'^2 nondecreasing in v (sharp form as the propagated statement)?"""
from cex import *;from lemma2 import mn;from scipy.optimize import brentq
from lines2 import prof as pr,dire,thr
print('a* =',brentq(lambda a:mn(a)[0]+1e-9,13.4,14.2,xtol=1e-5),mn(13.78))
p=P;N=1201;v,vp,Ar,E,C,ok=evolve(p,N,store=2);w,S=fields(Ar[:,0],vp);y=v[::2]
for q in (1,1e2,1e4):
    a=np.argmin(abs(y-q*p['eps']));w0,w1,w2=w[a][:,-1];S0,S1,S2=S[a][:,-1];r=Ar[a,1,0,-1];A0=w0*r;A1=w1*r-w0*S1;A2=w2*r-2*w1*S1-w0*S2;ro=S1/S0;H=S2-S1**2/2/S0
    print('y/eps %.3g'%(y[a]/p['eps']),'(V)/w %.5f'%((w2-ro*w1+ro*ro*w0/2)/w0),'square %.5f'%(2*(A1/2/A0+S1/r-ro/2)**2),'(2AA2-A1^2)/2A^2 %.5f'%((2*A0*A2-A1**2)/2/A0**2),'rest %.2e'%(1.5*ro**2*S0/r+H/r),'H/S %.5f'%(H/S0),'central K %.2e'%(-np.log(C[a,0]/vp[2*a])),flush=True)
def Pv(w,S,v):
    N=len(v);i=np.arange(0,N,2)[:,None];dv=v[None]-v[i];M=(np.arange(N)[None]>=i+8)&(i>=4)&(S[:,0]>1e-7*dv)
    with np.errstate(all='ignore'):
        x=2*(w[:,0]*S[:,2]+S[:,0]*w[:,2])*(1-S[:,0]/dv)+2*S[:,0]*S[:,2]*(-w[:,0]/dv+S[:,0]/dv**2)-2*S[:,1]*w[:,1];b=2*(w[:,0]*S[:,2]+abs(S[:,0]*w[:,2]))+2*abs(S[:,1]*w[:,1]);z=np.where(M,x/b,np.inf)
    k=np.unravel_index(z.argmin(),z.shape);return '%.4f'%z[k],float(v[2*k[0]]),float(v[k[1]]),'fraction<0 %.4f'%((z<0)[M].mean())
for k in (0,1,3):
    for N in (301,601):
        v,vp=lin(1.,N);h=pr(k)(v);h=h-h[0];s=thr(v,vp,h,30);d=dire(1,k)(v);d=d-d[0];d=d/np.ptp(d)*np.ptp(h)
        for f in (.5,.99):
            for nm,e in (('radial',h),('general',d)): print('(c)',k,N,f,nm,Pv(*fields(go(v,vp,np.array([s*f*h,s*f*e,0*v]),store=1,jump=1e9)[0][:,0],vp),v),flush=True)
