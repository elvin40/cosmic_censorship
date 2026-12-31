"""RATIO 1.2: largest M/P with s4 on the author's line ker_0.05_1_1.5. P,M: sums of increases/decreases of kappa(y,v) between stored cones. Also min kappa/(2(e^K-1)) over all labels."""
from s4 import *
def G(r,c,w): a=np.exp(-((r-c)/w)**2);b=np.exp(-((r+c)/w)**2);return a+b-2*r/w**2*((r-c)*a+(r+c)*b)
mx=G(np.linspace(0,1,2001)[1:],.05,.02).max();f=lambda r:1.5*G(r,.05,.02)/mx+(1-2*r)*np.exp(-(r/2.2)**8)
def crit(f,R,sc=(1e-2,1e-4,1e-6),N=801,c0=.1):
    c=c0;e=.05
    for x in sc: v,vp=sinhgrid(R,N,c,e,.7);t=thr(v,vp,f(v),1e-13);K=run(v,vp,t*(1-x)*f(v)[None],False,False)[2][0];c=v[np.nanargmax(K[:-2])];e=.3*x**.23*c
    return c
def rat(v,vp,h,j0):
    KK,SS,Kc,q=run(v,vp,ser(h,h));N=len(v);k=KK[:,1];D=np.diff(k,axis=0);i=np.arange(0,N,2)[1:,None];D=np.where(np.arange(N)[None]>=i,D,0);P=np.cumsum(np.maximum(D,0),0);M=np.cumsum(np.maximum(-D,0),0)
    with np.errstate(all='ignore'):
        z=np.where(P>0,M/P,0);z[:,:j0]=0;a=np.unravel_index(z.argmax(),z.shape);E=np.where((KK[:,0]>1e-6)&(np.arange(N)[None]>=np.arange(0,N,2)[:,None]),k/(2*np.expm1(KK[:,0])),9);E[:,:j0]=9
    return z[a],v[2*a[0]+2],v[a[1]],P[a],P[a]-M[a],E.min(),z,q
if __name__=='__main__':
    c=crit(f,3.);print('critical ray',c,flush=True)
    for eps in (1e-2,1e-4,1e-6,1e-8,1e-9):
        for N in (401,801,1601,3201):
            v,vp=sinhgrid(3.,N,c,.3*eps**.374*.3,.7);t=thr(v,vp,f(v),1e-15);a=rat(v,vp,t*(1-eps)*f(v),N//12);print('eps %.0e N %d rho %.5f at y %.3f v %.3f P %.4g kappa %.4g | min kappa/(2(e^K-1)) %.5f code %d'%(eps,N,*a[:6],a[7]),flush=True)
