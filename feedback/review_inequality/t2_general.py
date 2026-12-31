"""Backgrounds that are not self-similar, tuned to the threshold, independent solver.
Family 'slow' satisfies H1-H3; 'fast' has O(1)-scale oscillation of w (H2 violated, H1 and H3 hold); 'gap' has long intervals with a close to 0 (large C0).
Et = 2 int_0^inf Q(w(.+s)) ds with Q(w) = int theta^2 dx is the threshold functional without H2 (REVIEW 3.4)."""
import sys; import numpy as np
from lag import *
kind=sys.argv[1]; e2=float(sys.argv[2]); TT=float(sys.argv[3]); amp=float(sys.argv[4]) if len(sys.argv)>4 else 0.; om=float(sys.argv[5]) if len(sys.argv)>5 else 2.
d=.1 if kind!='fast' else .05; e=e2**.5; ts=np.linspace(0,TT+9,400001)
ka=1+.7*np.sin(4*ts) if kind!='gap' else .02+2.*(np.sin(2.5*ts)>0)*np.sin(2.5*ts)**2*2
A0=np.concatenate([[0],np.cumsum(.5*(ka[1:]+ka[:-1])*np.diff(ts))]); f=np.sqrt(ka)*np.exp(-A0)
xi=np.arange(1,int((TT+8)/e2/d))*d; xi=xi[xi<690]; tau=xi*e2; F=lambda y:np.interp(tau,ts,y)
integ=lambda w:np.concatenate([[w[0]*xi[0]],w[0]*xi[0]+np.cumsum(.5*(w[1:]+w[:-1])*np.diff(xi))])
w0=e*F(f)*(1+amp*np.sin(om*xi)); h=integ(w0); T=TT/e2; dt=.08 if kind!='fast' else .04
h=h*(1/geo(xi,h)['E'])**.5
al=tune(xi,h,T,.8,1.3,dt); h=al*h
def Et(xi,h,S,ds=.25):
    """frozen transport functional: rays shifted by s at fixed profile"""
    v=[]; 
    for s in np.arange(0,S,ds):
        k=xi>s+.01; v.append(geo(xi[k]-s,h[k])['a'].real) if k.sum()>50 else 0
    return 2*np.sum(v)*ds-v[0]*ds
print('%s eps2=%g amp=%g om=%g xi_max=%.0f: sup|w|/eps %.2f, sup|w_xi|/eps^3 %.2f'%(kind,e2,amp,om,xi[-1],abs(h[1:]-h[:-1]).max()/d/e,abs(np.diff(h,2)).max()/d**2/e**3))
bump=lambda c,s:np.exp(-((tau-c)/s)**2)
for n,g in (('bump',bump(.3,.12)),('oscill',np.cos(3*tau)*np.exp(-tau)),('near center',np.exp(-((xi-2)/.7)**2))):
    o,x1,h1=run(xi,h+1j*EPS*integ(e*g),T,dt,rec=int(.1/e2/dt)); A=o[:,1].real; dE=o[:,3].imag/EPS; dA=o[:,1].imag/EPS
    i=np.searchsorted(A,.35*A[-1]); j=np.searchsorted(A,.93*A[-1]); L=np.log(abs(dE/dE[0]))
    if n=='bump':
        E=o[:,3].real; m=o[:,1].real<.8*A[-1]; print('  E(t) range on A<0.8Aend: %.4f..%.4f, (E-1)/eps2 %.2f..%.2f; a/eps2 %.3f..%.3f, <a>/eps2 %.3f'%(E[m].min(),E[m].max(),(E[m].min()-1)/e2,(E[m].max()-1)/e2,o[:,2].real.min()/e2,o[:,2].real.max()/e2,A[-1]/T))
        print('  Etilde(0) = %.4f'%Et(xi,h,min(xi[-1]-5,8/e2)))
    print('  %-12s A=%.3f  rate/(2<a>) from dE on the last part: %.4f; from dA: %.4f; ln(dE/dE0)-2A: max %.3f'%(n,A[-1],(L[j]-L[i])/2/(A[j]-A[i]),np.log(abs(dA[j]/dA[i]))/2/(A[j]-A[i]),abs(L-2*A)[:j].max()),flush=True)
