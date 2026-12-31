"""Is solution 1 in the class E(M) of R1.md 3.6 (P<=M and C^{4M} norm <=M)? Lower bound of derivatives in X=r/(u_*-u) from Chebyshev coefficients: max|f^(m)| >= |c_m| 2^{2m-1} m! on an interval of length 1."""
from central import *; import dss; from bg import load; from math import lgamma,log
p,u=load('s1',48,64); h=u[:p.n].reshape(48,64); b,g,gb=dss.geo(p.o,h); I=np.linalg.solve(np.r_[[np.eye(64)[0]],p.o.D[1:]],np.vstack([np.zeros(48),(2/gb).T[1:]]))[-1]; xC=1/I
print('x_C=r_C/(u_*-u) in [%.3f,%.3f]'%(xC.min(),xC.max())); H1=(abs(h@p.o.D.T).max(1)/xC).max(); print('max|H_X| %.2f, so M >= %.2f'%(H1,H1))
c=abs(h@p.o.Vi.T); 
for M in(4,6,8,10,11):
    m=4*M; print('M=%d m=%d log10 lower bound of the C^m norm: %.1f'%(M,m,max(log(c[i,m],10)+((2*m-1)*log(2)+lgamma(m+1))/log(10)-m*log(xC[i],10) for i in range(48))))
