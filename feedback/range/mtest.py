"""(M) must never hold on a cone of a regular solution. Largest J/(N2) found."""
from ref import *;from prof import P;from upper import S0;from massratio import J
tt=np.linspace(.4,.92,14)
for n in P:
    R,h,hp=P[n];b=0;w=1.
    for f in (.9,.999,.99999):
        v,vp=lin(R,1201);A,E,C,T,last,nn=go(v,vp,S0[n]*f*h(v),store=2)
        for i in range(0,last-60,40):
            r=A[i//2,1,0,i:];m=2*A[i//2,3,0,i:];w=min(w,(1-m[1:]/r[1:]).min())
            for t in tt:
                j=slice(30,None,20);r2=r[j];m1=np.interp(t*r2,r,m)/r2;b=max(b,(J(t,m1,200)/(1-m[j]/r2)).max())
    print(n,'max J/N on regular runs %.3f'%b,'min 1-2m/r %.3f'%w)
