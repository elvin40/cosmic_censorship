"""exact check of the closed forms (3.2)-(3.4) of MONOTONE.md for d_y c1, d_y c2, and headline counterexample values"""
from ex2 import *
from exactser import M,at0,divx
v=Y+X
def cf(h):
    c=coeffs(h,2);H=h;I=lambda f:X*M(f)                       # int_y^v f dw = x M f
    th0=H-M(H);J1=I(th0*th0);k1p=divx(divx(J1));c1=c[0];m=M(c1);D=at0(c1)
    # h1=int_0^y k1'(u,v) theta0(u,v) du ; phi1 = M(h1 - h c1) + M(h) m
    from exactser import inty
    h1=inty(k1p*th0);ph1=M(h1-H*c1)+M(H)*m;th1=h1-ph1;G1=I(divx(th0*th0))
    J2=I(2*th0*th1+th0*th0*(G1-c1));k2p=divx(divx(J2))+(2*m-D)*k1p
    return dv(c1)==k1p,dv(c[1])==k2p-c1*k1p
if __name__=='__main__':
    for h in (v,v**2-3*v,-9*v-6*v**2+26*v**3+8*v**4-18*v**5): print('formulas for c1\', c2\' exact:',cf(h))
    h=-9*v-6*v**2+26*v**3+8*v**4-18*v**5;c=coeffs(h,4);D=[dv(p) for p in c]
    for y in (fmpq(97,100),fmpq(98,100),fmpq(99,100),fmpq(1)):
        q=quant([E(p,y,1) for p in c],[E(p,y,1) for p in D]);print('label',y,{k:'%.10g'%float(q[k][0]) for k in ('R3','R4','Q=c1c3-c2^2/2','S=c3-c2^2/2c1')},'signs of d_y:',[(q[k][1]>0)-(q[k][1]<0) for k in ('R3','R4','Q=c1c3-c2^2/2','S=c3-c2^2/2c1')])
    b=2*v-1;P=[ctx.constant(1),b]
    for _ in range(5):P.append(2*b*P[-1]-P[-2])
    # interior drop of S3: datum of suite.log
    from flint import fmpq as f
    co=(512,-3144,8800,-12288,8192,-2048);h=sum((q*v**(k+1) for k,q in enumerate(co)),ctx.constant(0));c=coeffs(h,4)
    for i in range(3,9):
        y=f(i,20);a=[E(p,y,1) for p in c];print('interior datum',co,'y',y,'S3=%.8g R3=%.6f'%(float(a[2]-a[1]**2/(2*a[0])),float(a[0]*a[2]/a[1]**2)))
