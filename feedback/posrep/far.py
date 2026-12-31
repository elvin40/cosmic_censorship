"""Core f0 near threshold, outer slope x0 for z<z1 and x1 beyond (log ramp up to D). kappa-type derivative in the core amplitude, times e^(1-2g)*z^2, at rays z; ms = -log10 e."""
import sys;A_=sys.argv;AR=A_[1:];sys.argv=['x','0','0','1']
from opt3 import *
np.set_printoptions(precision=3,suppress=True,linewidth=220)
def two(v,x0,x1,z1,D,d0=.3):
    z=np.maximum(v-VC-.05,0.);L=lambda d:.5*np.log1p((z/d)**2);return x0*(L(d0)-L(z1))+x1*(L(z1)-L(D))
if __name__=='__main__':
    N=int(AR[0]);x0,x1,z1,D=map(float,AR[1:5]);v,vp=mk(N,VC+3*D,1e-3,.25,.7);q=v[::2];sc=corew(v,vp);g=two(v,x0,x1,z1,D);J=[int(np.argmin(abs(q-VC-z))) for z in 10.**np.arange(1,np.log10(D)+.1)];o=[];ms=np.arange(4.5,8.6,.5)
    for m in ms:
        e=10**-m;A,E,C,T,l,n=go(v,vp,np.vstack([sc*(1-e)*f0(v)+g,sc*f0(v)]))
        if l<len(v)-1: print(AR,'singular');sys.exit()
        K=Klog(E,vp[::2]);o.append(K[1][J]*e**(1-2*g_)*(q[J]-VC)**2)
    o=np.array(o).T
    print(AR,'cerr %.0e'%np.nanmax(C[:,8]))
    for i,j in enumerate(J): print('  z %.3g c %.2f K %.4f'%(q[j]-VC,g[::2][j],K[0][j]),o[i]/np.abs(o[i]).max(),'max %.3g'%np.abs(o[i]).max(),flush=True)
