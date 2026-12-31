"""Independent check of the negative sign at fixed radius: two amplitudes, plain evolution with dn.rhs (no derivative code), K at fixed r on one ray. rcheck.log"""
from data import *
def ray(v,h0,j):
    N=len(v);h=h0.copy();K=np.zeros(N);k1,f1,k2,f2=np.zeros((4,N));o=np.zeros(3);R=[];Q=[]
    for i in range(j-3):
        R.append(np.sum((np.exp(-K[i+1:j+1])+np.exp(-K[i:j]))*np.diff(v[i:j+1]))/2);Q.append(K[j])
        dn.rhs(v,h,K,i,N,k1,f1,o);d=v[i+1]-v[i];dn.rhs(v,h+d*f1,K+d*k1,i+1,N,k2,f2,o);h[i+1:]+=d*(f1+f2)[i+1:]/2;K[i+1:]+=d*(k1+k2)[i+1:]/2
    return np.array(R),np.array(Q)
for k,e,V in (('fam1.9444_1.8322',1e-4,6.327),('fam1.9444_1.8322',1e-6,5.023),('ref_far_M_0.3_0',1e-4,7.44)):
    c,ex=centre(k,e) if k[:3]=='fam' else (6.07,.374);V0=V
    for N in (401,801,1601):
        v=grid(k,N,c,e,ex) if k[:3]=='fam' else refcma.vgrid('far',N);h=L[k][1](v+1e-300);h=h*thr(v,h,1e-14);j=int(np.searchsorted(v,V));o=[]
        a,b=[ray(v,h*(1-x*e),j) for x in (1.05,.95)];g=np.linspace(.9,.1,400)*v[j];d=np.interp(-g,-b[0],b[1])-np.interp(-g,-a[0],a[1]);i=int(np.argmin(d));q=np.interp(-g,-a[0],a[1])
        m=min(len(a[1]),len(b[1]));print('%-16s eps %.0e (1.05 against 0.95) N %4d ray v %.3f: change of K at fixed radius, minimum %.3e at r/v %.3f where K=%.4f (divided by step 0.1 eps: %.3f); at the end %.3e; minimum change at fixed cone label %.3e'%(k,e,N,v[j],d[i],g[i]/v[j],q[i],d[i]/(.1*e),b[1][-1]-a[1][-1],(b[1][1:m]-a[1][1:m]).min()),flush=True)
