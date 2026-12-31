"""The homoclinic loops at K=1/3: sup over the cone of |theta-theta_*|, and total change of some features between the two ends against their excursion."""
from load import *; from gen import NAMES; from data import css
import sys
h0,_=css(0); X=np.r_[np.geomspace(1e-5,.5,60),1-np.geomspace(.5,1e-7,80)[1:],1.]
from scipy.integrate import quad
x=np.linspace(0,1,4001); H=h0(x); ph=np.r_[0,np.cumsum((H[1:]+H[:-1])/2)*x[1]][1:]/x[1:]; ts=np.interp(X,x[1:],H[1:]-ph)
for k in range(9):
    o=load('orb/homo_%d.npz'%k); d=abs(o['P']-ts).max(1); i=int(d.argmax()); e=i+int(d[i:].argmin()); F=o['F'][:e+1]; r=abs(F[-1]-F[0])/np.ptp(F,axis=0); Q=lambda s:F[-1][NAMES.index(s)]-F[0][NAMES.index(s)]
    f=o['F'][:e+1]; L=lambda s:f[:,NAMES.index(s)]
    print(k,'b-range %.1f sup dist: start %.4f max %.3f (t=%.1f) end %.4f (t=%.1f) | end-to-end change / excursion over %d features: median %.4f 95%% %.4f max %.3f | log(1-mu_C): start %.4f min %.4f max %.4f end %.4f'%(o['b'][-1],d[0],d[i],o['t'][i]-o['t'][0],d[e],o['t'][e]-o['t'][0],len(r),np.median(r),np.quantile(r,.95),r.max(),L('log(1-mu_C)')[0],L('log(1-mu_C)').min(),L('log(1-mu_C)').max(),L('log(1-mu_C)')[-1]))
