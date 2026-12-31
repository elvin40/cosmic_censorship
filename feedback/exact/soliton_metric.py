import sympy as sp
from lib import *
t,Y,y,z=X=sp.symbols('t Y y z',positive=True); p,a,b=sp.symbols('p a b'); m1,m2=sp.symbols('m1 m2')
def metric(d,m1,m2,p,a,b):
    s=[sp.Rational(1+d,2),sp.Rational(1-d,2)]; m=[m1*Y**(-s[0])*t**(-s[0]),m2*Y**(-s[1])*t**(-s[1])]; g0=[t**(2*s[0]),t**(2*s[1])]
    Q=sum(m[i]**2*g0[i] for i in(0,1)); N=[m[i]*g0[i] for i in(0,1)]
    f=t**p*Y**a*(1-Y**2)**b*Q
    x=t*(Y+1/Y)/2; xt,xY=sp.diff(x,t),sp.diff(x,Y)
    g=sp.zeros(4,4); g[0,0]=f*(xt**2-1); g[0,1]=g[1,0]=f*xt*xY; g[1,1]=f*xY**2
    for i in(0,1):
        for j in(0,1): g[2+i,2+j]=sp.expand(Y*((g0[i] if i==j else 0)-(Y**2-1)/(Y**2*Q)*N[i]*N[j]))
    return g
