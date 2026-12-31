"""Symbolic + random check of the source identities used for the convex class (ORDERING.md section 4)."""
import sympy as sp, random
r,u=sp.symbols('r u',positive=True)
ok=[]
for trial in range(4):
    a=[sp.Rational(random.randint(-5,5),random.randint(1,4)) for _ in range(6)]
    h=sum(a[n]*r**n for n in range(6)); av=lambda f:sp.expand(sp.integrate(sp.expand(f),(r,0,r)))/r
    # g truncated Taylor series of exp(int s p^2), order M; identities hold for g_r = r g p^2 to that order
    M=9; hb=av(h); p=sp.expand((h-hb)/r); I=sp.integrate(sp.expand(r*p**2),(r,0,r))
    g=sp.series(sp.exp(I),r,0,M).removeO(); y=sp.series(sp.expand(g*p**2),r,0,M-2).removeO()
    gb=sp.expand(av(g)); rhs=gb/2*sp.diff(h,r)+(g-gb)*(h-hb)/(2*r)
    w=sp.diff(h,r); c=sp.diff(w,r); Y=sp.expand(3*sp.integrate(sp.expand(r**2*y),(r,0,r))/r**3)
    q=r*Y/6; E=(y-Y)/2; D=sp.expand((y-Y)/r)
    low=lambda e,n:sp.expand(sp.series(sp.expand(e),r,0,n).removeO())
    w_u=sp.diff(rhs,r); r1=w_u-gb/2*c-(2*q*w+E*r*p)
    J=(3*y/2-7*Y/6)*w+r*p*sp.diff(y,r)/2-2*(y-Y)*p
    c_u=sp.diff(w_u,r); r2=c_u-gb/2*sp.diff(c,r)-(3*q*c+J)
    yp,ypp=sp.diff(y,r),sp.diff(y,r,2)
    Jp=w*(2*yp-sp.Rational(11,2)*D)+(3*y/2-7*Y/6)*c+r*p*ypp/2+p*(-sp.Rational(5,2)*yp+10*D)
    r3=sp.diff(J,r)-Jp
    J2=(y-2*Y/3)*w+(y-Y)*w/2+r*p*yp/2-2*(y-Y)*p
    ok.append([low(r1,5)==0,low(r2,4)==0,low(r3,3)==0,sp.expand(J-J2)==0])
print(ok); assert all(all(x) for x in ok)
