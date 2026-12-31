"""Example 4.4: blocks of diag(2,1/2) of length k=1,2,3,.. separated by a quarter turn. Exponent of the product tends to 0, while the limit measure has exponent log 2."""
import numpy as np
M=np.eye(2); l=0.; N=0; R=np.array([[0,-1.],[1,0]]); D=np.diag([2,.5])
for k in range(1,101):
    for _ in range(k): M=D@M; s=np.abs(M).max(); M/=s; l+=np.log(s); N+=1
    M=R@M
r=l/N/np.log(2); print('exponent/log 2 =',r,'after',N,'steps'); assert abs(r)<.02
