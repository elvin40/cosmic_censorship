"""Symbolic checks of the identities used in T2_TWIST.md (T^2 symmetry, twist K, areal time R)."""
import sympy as sp
R,th=sp.symbols('R theta',positive=True); K=sp.symbols('K',positive=True)
U,A,al,be=[sp.Function(n)(R,th) for n in ('U','A','alpha','beta')]
sq=sp.sqrt(al); D=sp.diff
h=D(U,R)**2/sq+sq*D(U,th)**2+sp.exp(4*U)/(4*R**2)*(D(A,R)**2/sq+sq*D(A,th)**2)
bR=sq*R*h-sp.exp(2*be)*K**2/(4*R**3)
bth=2*R*(D(U,R)*D(U,th)+sp.exp(4*U)/(4*R**2)*D(A,R)*D(A,th))
aR=-al*sp.exp(2*be)*K**2/R**3
URR=al*D(U,th,2)-D(U,R)/R+aR*D(U,R)/(2*al)+D(al,th)*D(U,th)/2+sp.exp(4*U)/(2*R**2)*(D(A,R)**2-al*D(A,th)**2)
ARR=al*D(A,th,2)+D(A,R)/R+aR*D(A,R)/(2*al)+D(al,th)*D(A,th)/2-4*D(A,R)*D(U,R)+4*al*D(A,th)*D(U,th)
def red(e):
    e=sp.expand(e.doit())
    for _ in range(2):
        e=e.subs({D(U,R,2):URR,D(A,R,2):ARR}).subs({D(al,R):aR,D(be,R):bR}).subs(D(be,th),bth).doit()
    return sp.simplify(sp.expand(e))
w=K**2*sp.exp(2*be)/R**2
zP,zQ=2*R*D(U,R),sp.exp(2*U)*D(A,R); JP,JQ=2*R*sq*D(U,th),sq*sp.exp(2*U)*D(A,th)
xP=zP-1; e=zP**2+zQ**2+JP**2+JQ**2; Y=lambda f:R*sq*D(f,th)
T=lambda f:-R*D(f,R)   # d/dtau, tau=-ln R
cc=sp.symbols('cc')
chk={
 'N_c':T(((zP-cc)**2+zQ**2+JP**2+JQ**2+w)/sq)+D(2*R*((zP-cc)*JP+zQ*JQ),th)-(-2*(zQ**2+JP**2)+2*cc*(zQ**2-JQ**2)-(cc**2-4)/2*w)/sq,
 'w_tau':T(w)-w*(2-e/2+w/2),
 'Y ln w = z.J':Y(sp.log(w))-(zP*JP+zQ*JQ),
 'z_P':T(zP)-(-Y(JP)+w/2*zP-zQ**2+JQ**2),
 'J_P':T(JP)-((-1+w/2)*JP-Y(zP)),
 'z_Q':T(zQ)-(-Y(JQ)+w/2*zQ+xP*zQ-JP*JQ),
 'J_Q':T(JQ)-((-1+w/2)*JQ-Y(zQ)-xP*JQ+JP*zQ),
 'H':T((e+w+4)/sq)+D(2*R*(zP*JP+zQ*JQ),th)+2*(zQ**2+JP**2)/sq,
 'K':T((xP**2+zQ**2+JP**2+JQ**2+w+3)/sq)+D(2*R*(xP*JP+zQ*JQ),th)+2*(JP**2+JQ**2)/sq,
 'N_2':T(((zP-2)**2+zQ**2+JP**2+JQ**2+w)/sq)+D(2*R*((zP-2)*JP+zQ*JQ),th)-(2*zQ**2-2*JP**2-4*JQ**2)/sq,
}
ok=True
for n,v in chk.items():
    r=red(v); print(n,r); ok&=(r==0)
# constraint: kappa^2-|k|^2 = |J|^2/2 on areal slices
x2,j2,ww=sp.symbols('x2 j2 w'); kap=(3+x2+j2+ww)/4
r=sp.simplify(kap**2-(kap-1)**2-(1+x2)/2-2*ww/4-j2/2); print('constraint',r); ok&=(r==0)
# Kasner state z=c: rates and numerator of Kretschmann scalar
c=sp.symbols('c'); k1,k2,k3=c*(c-2)/4,c/2,1-c/2; k=sp.factor(k1+k2+k3)
print('sum p=1, sum p^2=1:',sp.simplify(k1**2+k2**2+k3**2-k**2)); ok&=sp.simplify(k1**2+k2**2+k3**2-k**2)==0
print('k1k2k3 =',sp.factor(k1*k2*k3))
# homogeneous twist passage: conserved (w+z^2+4)/z
z,ws=sp.symbols('z w'); C=(ws+z**2+4)/z
r=sp.simplify(sp.diff(C,z)*ws*z/2+sp.diff(C,ws)*ws*(2-z**2/2+ws/2)); print('C',r); ok&=(r==0)
# flat state, center equations: I0=zeta^2+w+b^2/4
ze,b=sp.symbols('zeta b'); I0=ze**2+ws+b**2/4
r=sp.expand(sp.diff(I0,ze)*(ws-b**2/4)+sp.diff(I0,ws)*(-2*ze*ws)+sp.diff(I0,b)*ze*b); print('I0',r); ok&=(r==0)
assert ok; print('ALL PASS')
