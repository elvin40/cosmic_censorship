"""Each rate -4n/3 is algebraically double: d/dd' of |eta|^{d'} 2F1(-d'/2,-d'/2;3/2;z) at d'=2m is smooth at z=1 and solves
(6.1), because the singular coefficient ~1/Gamma(-d'/2)^2 has a double zero. Here m=0,1."""
import mpmath as mp
mp.mp.dps=40
U=lambda d,e,R: abs(e)**d*mp.hyp2f1(-d/2,-d/2,1.5,(R/e)**2)
def W(m,e,R): return mp.diff(lambda d:U(d,e,R),2*m,h=mp.mpf(10)**-12)
for m in (0,1):
    e,R=mp.mpf('-1'),mp.mpf('.6')
    f=lambda a,b:W(m,a,b)
    h=mp.mpf(10)**-5; c=f(e,R)
    res=(f(e+h,R)-2*c+f(e-h,R))/h**2+(f(e+h,R)-f(e-h,R))/(2*h)/e-(f(e,R+h)-2*c+f(e,R-h))/h**2-2/R*(f(e,R+h)-f(e,R-h))/(2*h)
    print('m',m,'PDE residual',mp.nstr(res,3),'(field %s)'%mp.nstr(c,5))
# smoothness at z=1: Taylor coefficients in z of dF/dd' at d'=2m; singular part (1-z)^(3/2+2m) would give decay n^-(5/2+2m)
for m in (0,1):
    co=lambda n: mp.diff(lambda d: mp.rf(-d/2,n)**2/(mp.rf(1.5,n)*mp.factorial(n)),2*m,h=mp.mpf(10)**-15)
    print('m',m,'Taylor coeffs of dF/dd\'',[mp.nstr(co(n),5) for n in range(m,m+5)])
