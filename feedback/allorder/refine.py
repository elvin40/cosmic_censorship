# refinement of (a) smallest a1a2a3 coefficient and (b) non-convexity of W4 in the covariance
import numpy as np
from mser import *
from mixed3 import basis,val
import conv
x=np.load('m3_log1_3.npy')
for N in (61,121,241): v=grid(N,2.);print('M3 log1',N,val(x,basis('log1',8,v),v,3))
r=conv.job(('log1',2,1,600,81,));print('conv search end',r[4])
for N in (81,161,321): v=grid(N,2.);H=r[5].reshape(2,-1)@basis('log1',8,v);E=conv.Emat(H,v);print(N,'E11 E12 E22 (E12=half cross coefficient)',E[0,0],E[0,1],E[1,1],'E12^2/(E11E22)',E[0,1]**2/E[0,0]/E[1,1])
