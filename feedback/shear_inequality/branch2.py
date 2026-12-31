"""Second order in eps of (round, p0=lam sin^2 P), Y=eps w d_phi+eps^2 g d_theta. p-equation: m q1 = R[g]. R must be O(theta^4) at a pole."""
import sympy as sp
t=sp.symbols('theta'); a,b,d,l,l2,M0,M1,M2=sp.symbols('a b d lam lam2 M0 M1 M2'); D=sp.diff; s,c=sp.sin(t),sp.cos(t)
g=a*t+b*t**3+d*t**5; m=s**2*(M0+M1*t**2+M2*t**4); wp=m/s; p0=s**2*(l+l2*t**2)
z=D(s**2*m,t)/(4*s**2)                      # zeta_1, phi frame
x=m**2/4                                     # |h1|^2/2
de=D(s*g,t)/s; hg=(D(g,t)-g*c/s)/2           # div Y2, h2_thth
k2=de/2-x                                    # kappabar_2
# torsion: -2 zeta2 = d k2 - div h2 + d de/2 - (L_Y1 zeta1)_theta, (L_Y1 zeta1)_theta = (s z) w'
z2=-(D(k2,t)-(D(s**2*hg,t)/s**2)+D(de,t)/2-s*z*wp)/2
Sp=D(z2,t)-c/s*z2-z**2-hg                    # theta=2: -theta h/2
R=Sp-g*D(p0,t)-de*p0+x*p0
ser=sp.series(sp.simplify(R),t,0,5).removeO(); print('R at pole:',[sp.factor(sp.expand(ser).coeff(t,k)) for k in range(5)])
