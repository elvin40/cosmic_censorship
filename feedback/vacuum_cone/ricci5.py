# Symbolic check: 4+1 vacuum, biaxial squashed three-sphere, in the variables of the scalar model.
# ds^2 = -g gb du^2 - 2 g du dr + r^2/4 [e^{2B}(s1^2+s2^2) + e^{-4B} s3^2]
import sympy as sp
u,r,th,ph,ps=sp.symbols('u r theta phi psi',positive=True)
G,H,B=[sp.Function(n)(u,r) for n in('G','H','B')]   # G=g, H=gb
e2,e4=sp.exp(2*B),sp.exp(-4*B)
X=[u,r,th,ph,ps]
M=sp.zeros(5)
M[0,0]=-G*H; M[0,1]=M[1,0]=-G
q=r**2/4
M[2,2]=q*e2; M[3,3]=q*(e2*sp.sin(th)**2+e4*sp.cos(th)**2); M[4,4]=q*e4; M[3,4]=M[4,3]=q*e4*sp.cos(th)
I=M.inv().applyfunc(sp.simplify)
Ga=[[[sum(I[a,d]*(sp.diff(M[d,b],X[c])+sp.diff(M[d,c],X[b])-sp.diff(M[b,c],X[d])) for d in range(5))/2 for c in range(5)] for b in range(5)] for a in range(5)]
def ric(b,c):
    return sum(sp.diff(Ga[a][b][c],X[a])-sp.diff(Ga[a][b][a],X[c])+sum(Ga[a][a][d]*Ga[d][b][c]-Ga[a][c][d]*Ga[d][b][a] for d in range(5)) for a in range(5))
rho=(4*sp.exp(-2*B)-sp.exp(-8*B))/3              # scalar curvature of the orbit / 6, unit radius
Wp=sp.Rational(4,3)*(sp.exp(-2*B)-sp.exp(-8*B))
Br,Bu=sp.diff(B,r),sp.diff(B,u)
Gr=2*r*Br**2*G                                     # (E1)
Hr=(-2*H+2*G*rho)/r                                # (E2)
Brr=sp.diff(B,r,2)
Bur=(H*Brr+(3*H/r+Hr)*Br-3*Bu/r-G*Wp/r**2)/2       # (E3)
def red(e):
    e=e.subs(sp.diff(G,u,r),sp.diff(Gr,u)).subs(sp.diff(G,r,2),sp.diff(Gr,r)).subs(sp.diff(H,r,2),sp.diff(Hr,r)).subs(sp.diff(H,u,r),sp.diff(Hr,u))
    for _ in range(3):
        e=e.subs(sp.diff(B,u,r),Bur).subs(sp.diff(G,r),Gr).subs(sp.diff(H,r),Hr)
    return sp.simplify(sp.expand(e))
print('R_rr',red(ric(1,1))); print('R_ur',red(ric(0,1))); print('R_thth',red(ric(2,2))); print('R_psps',red(ric(4,4)))
# R_uu gives the law on ingoing rays. D=d_u-(H/2)d_r, d/dt=(2r/H)D, A=H/G, 1+a=rho/A, zeta=-sqrt2 dB/dt
Ruu=red(ric(0,0))
Gu,Hu=sp.symbols('Gu Hu')
s=Ruu.subs(sp.diff(G,u),Gu).subs(sp.diff(H,u),Hu)
D=lambda f: sp.diff(f,u)-H/2*sp.diff(f,r)
dt=lambda f: 2*r/H*D(f)
law=dt(sp.log(H/G))-(-2*(rho*G/H-1)+2*dt(B)**2)
law=red(law).subs(sp.diff(G,u),Gu).subs(sp.diff(H,u),Hu)
print('ratio of R_uu and the law (must not contain derivatives of A):',sp.factor(sp.simplify(s/law)))
th_=r*Br
print('theta law',red(dt(th_)-((2*(rho*G/H-1)+sp.Rational(1,2))*th_-sp.Rational(3,2)*dt(B)-G/H*Wp)))
h=th_+sp.Rational(3,2)*B
print('h law',red(D(h)-((2*G*rho-sp.Rational(3,2)*H)*th_-G*Wp)/(2*r)))
b=sp.symbols('b'); R=(4*sp.exp(-2*b)-sp.exp(-8*b))/3
print('(log rho)"',sp.factor(sp.simplify(sp.diff(sp.log(R),b,2).rewrite(sp.exp))), ' zero of rho at B =',-sp.log(4)/6, float(-sp.log(4)/6))
