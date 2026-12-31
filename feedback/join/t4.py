# check of wprof against the exact first cone (h known): r|h_r| and r phi_r
from t2 import *
v,vp,(A,E,C,T,last,n)=run(core,1.3,2401,2e-3,2,False);r,th,w,mu=wprof(v,vp,A,0);h=1.3*core(v)
we=v*1.3*exp(-((v-1)/B)**2)*(1-2*v*(v-1)/B**2)
q=(v>.3)&(v<1.9);print('rel. error of |w| on first cone',max(abs(abs(w)-abs(we))[q])/max(abs(we)))
