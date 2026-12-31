"""Exact checks. (1) general p,q reflection s -> -n-s for k=Hess f - f h on dr^2+a^2 S^p+b^2 E^q (Ric_E=lam).
(2) q=0 limit: chi=-log(T), modes, log partner. (3) D-dimensional Kasner: twist mode rate 2/(D-1), Kasner control 2/3 at D=4."""
import sympy as sp
# (1) TT tensor k=diag(k0,k1 a^2,k2 b^2): first-order TT system + second-order Lichnerowicz eigenvalue, checked on the constraint surface
r,p,q,L=sp.symbols('r p q lam'); n=p+q
a,b,f=[sp.Function(x)(r) for x in 'abf']
A=sp.diff(a,r)/a; B=sp.diff(b,r)/b
App=n-(p-1)*(A**2-1/a**2)-q*A*B      # a''/a
Bpp=n-(q-1)*B**2+L/b**2-p*A*B        # b''/b
fpp=(n+1)*f-(p*A+q*B)*sp.diff(f,r)
sub=lambda e:sp.simplify(e.subs({sp.diff(a,r,2):a*App,sp.diff(b,r,2):b*Bpp,sp.diff(f,r,2):fpp}))
f1=sp.diff(f,r); k0=fpp-f; k1=A*f1-f; k2=B*f1-f
print('trace',sp.simplify(k0+p*k1+q*k2))
d=lambda e:sub(sp.diff(e,r))
con=lambda e:e  # constraint: p A'' + q B''=n
C=sp.Eq(p*App+q*Bpp,n)
print('div (0 on constraint):',sp.factor(sp.simplify((d(k0)+p*A*(k0-k1)+q*B*(k0-k2))/(p*App+q*Bpp-n))))
# rr component of rough Laplacian + 2 Riem(k): Delta k_rr = k0''+(pA+qB)k0' -2p A^2(k0-k1)-2qB^2(k0-k2); 2R_{r i r j}k^{ij} = 2(-p App k1 - q Bpp k2)
# expected: Delta_h k + 2Riem(k) = mu k with one mu (s-independent) => tau^{2+s}k solves iff s(s+n)=const
lap=d(d(k0))+(p*A+q*B)*d(k0)-2*p*A**2*(k0-k1)-2*q*B**2*(k0-k2)+2*(-p*App*k1-q*Bpp*k2)
a0,a1,b0,b1,f0,ff=sp.symbols('a0 a1 b0 b1 f0 ff')
ev=lambda e:e.subs({f1:ff,sp.diff(a,r):a1,sp.diff(b,r):b1}).subs({f:f0,a:a0,b:b0})
num=dict(p=sp.Rational(7,3),q=sp.Rational(5,4),lam=sp.Rational(3,2)); S={p:num['p'],q:num['q'],L:num['lam']}
Ce=ev(p*App+q*Bpp-n).subs(S).subs({a0:sp.Rational(7,5),b0:sp.Rational(11,10),b1:sp.Rational(3,4)})
for a1v in sp.solve(Ce,a1):
    P={a0:sp.Rational(7,5),b0:sp.Rational(11,10),b1:sp.Rational(3,4),a1:a1v,f0:sp.Rational(9,5),ff:sp.Rational(2,3)}
    mu=sp.N(ev(lap).subs(S).subs(P)/ev(k0).subs(S).subs(P),20); nn=num['p']+num['q']
    print('rr eigenvalue mu at a rational (p,q) =',mu,' expected s(s+n) at s=-1 (gauge solution fixes the constant):',sp.N(1-nn,20),'; roots of s(s+n)=1-n: -1 and',1-nn)
# (2)
T,x,l=sp.symbols('T x l',positive=True)   # T = time to blow-up, radius x
box=lambda v:sp.diff(v,T,2)-(sp.diff(v,x,2)+2*sp.diff(v,x)/x)
u=-sp.log(T); print('u_tt-Lap u-e^{2u}=',sp.simplify(box(u)-sp.exp(2*u)))
lin=lambda v:sp.simplify(box(v)-2*v/T**2)
print('shift 1/T:',lin(1/T),' log partner log(T^2-x^2)/T:',lin(sp.log(T**2-x**2)/T),' 1/T-term of log T/T alone:',lin(sp.log(T)/T))
# (3)
D=sp.symbols('D'); p1=-(D-3)/(D-1); p2=2/(D-1)
print('Kasner sums',sp.simplify(p1+(D-2)*p2),sp.simplify(p1**2+(D-2)*p2**2),' rate',sp.factor(-(1+p1-2*p2)),' (1-p1)/(1-p2)=',sp.factor((1-p1)/(1-p2)))
