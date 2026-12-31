import numpy as np
from modes import *
def E3(p,pt,k,o):   # residual of feq3 (times u); pt=d_tau psi
    x,D,I=o; g,gt,V,q=metric(p,k,o); h=1e-30
    y=gt/g; return g,gt,y,q
def cons(p,chi,lam,k,o):
    x,D,I=o; e=1e-30
    g,gt,V,q=metric(p+1j*e*chi,k,o); y=gt/g
    yu=lam*1j*y.imag+x*(D@y)      # d_tau of the perturbation = lam*imag part
    pu=x*q+k+lam*1j*e*chi
    R=g*yu-2*x*(pu**2-gt*pu*q); return abs(R.real).max(),abs(R.imag/e).max()
for n,cT in ((2.,-.2176353313),(3.,-.3),(4.,-.3),(2.5,-.3)):
    p,k,o,d,r=solve(cT,45,1.05,n=n); w,v=rates(p,k,o)
    print('n',n,'cT',(k*k-2*np.exp(2*p[0]/k))/3,'step',d,'rates',np.round(w[:6],6),'1+k^2',1+k*k)
    for j in range(3): c=v[:,j].real; print('   constraint residual',w[j].real,cons(p,c/abs(c).max(),w[j].real,k,o))
    if n==2:
        x,D,I=o; g,gt,V,q=metric(p,k,o); c=v[:,0].real/v[0,0].real
        for i in range(0,45,5): print('%.4f chi %.6f g %.5f gt %.5f psi-psi0 %.5f xq %.5f'%(x[i],c[i],g[i],gt[i],p[i]-p[0],x[i]*q[i]))
