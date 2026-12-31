"""ANALYTIC 3.5: domain cut at R below the critical ray; local slope of K(y,y) against log 1/(R-y) at the threshold of [0,R]. s4."""
from s4 import *
f=lambda v:v*np.exp(-((v-1.2)/.35)**2)
for R in (2.0,2.6):
    for N in (801,1601):
        v,vp=sinhgrid(R,N,R,1e-6,.8);t=thr(v,vp,f(v),1e-15);K=run(v,vp,t*(1-1e-13)*f(v)[None],False,False)[2][0];x=R-v;q=[np.interp(np.log(a),np.log(x[:-1][::-1]),K[:-1][::-1]) for a in 10.**-np.arange(1,5.6,.5)];print('R',R,N,'slopes per half decade',np.round(np.diff(q)/np.log(10)*2,4),flush=True)
