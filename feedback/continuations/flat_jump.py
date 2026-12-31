"""(1) k^2 at which b_reg leaves the window (b-,b+). (2) size of the free coefficient of the regular-center continuation of the echoing solution
at leading order (gr-qc/0304070 eqs (Upert),(V_f_numerical)): singular part of U at H = eps^(1/2)(-F'+F)(tauhat), F=-G, eps^(1/2)G'=-V_f.
(3) random check of the two sign facts used in Theorems 1 and 2."""
import sys; sys.dont_write_bytecode=True
from family import *
def gap(K):
    k=np.sqrt(K); B=60/K; return bis(lambda b:side_center(k,b)>0,-B,B,50)-bis(lambda b:ext(k,b)==1,-B,0.,50)
lo,hi=.15,.2
for _ in range(12):
    m=(lo+hi)/2; lo,hi=(m,hi) if gap(m)<0 else (lo,m)
print('b_reg=b+ at k^2 =',(lo+hi)/2)
w=2*np.pi/3.445453; print('|B+_reg| =',1.2128648e-3*np.sqrt(1+1/w**2))
rng=np.random.default_rng(0); k=rng.uniform(.01,.57,10**6); a=rng.uniform(-50,0,10**6); t=rng.uniform(-50,50,10**6)
e=e2l(k,a,t)                                    # may be <0 outside the physical region; bound e<1+k^2
print('center side: e^{2lam} < 1+k^2 always:',bool((e<1+k*k).all())); al=rng.uniform(1,50,10**6)
print('exterior: dth/ds>0 on th=1/k:',bool((((1/k+k)**2-1-k*k)/k>0).all()))
