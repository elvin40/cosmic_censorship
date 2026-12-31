"""3(f): largest ratio M/P of the decreases to the increases of kappa(y,v)=s dK/ds (sums between stored cones), line 'ker' of RATIO.md 3.1; also min kappa/(2(e^K-1)) with K>=1e-6 for the two log lines at 1e-6."""
from lines import *
R,f=B['ker'][:2];c,g=cray(R,f,801,.23,1e-8,.3);print('critical ray',c)
for e in (1e-2,1e-4,1e-6,1e-8,1e-9):
    for N in (801,1601,3201):
        v,vp=clus(3.,N,c,.3*e**.374*.3,.7);h=f(v);t=thr(v,vp,h);h=t*(1-e)*h;A,E,C,T,l,n=go(v,vp,[h,h],store=1,jump=1e9);k=Klog(np.moveaxis(A[:,0],1,0),vp)[1];i=np.arange(0,N,2)[:,None];D=np.where(np.arange(N)[None]>=i[1:],np.diff(k,axis=0),0);P=np.cumsum(np.maximum(D,0),0);M=np.cumsum(np.maximum(-D,0),0)
        with np.errstate(all='ignore'): q=np.where(P>0,M/P,0);q[:,:N//12]=0;a=np.unravel_index(q.argmax(),q.shape)
        print('eps %.0e N %d thr %.12f last %d max|c| %.1e largest M/P %.5f at y %.3f v %.3f P %.4g'%(e,N,t,l,np.max(C[:,8]),q[a],v[2*a[0]+2],v[a[1]],P[a]),flush=True)
        del A,k,D,P,M,q
