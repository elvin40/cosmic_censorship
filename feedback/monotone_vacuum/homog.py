"""Exact checks (sympy). Vacuum class A Bianchi in Wainwright-Hsu variables as in Ringstrom gr-qc/0006035 (2.1)-(2.3);
prime = d/dtau, tau increases AWAY from the singularity. All printed residuals must be 0."""
import sympy as sp
Sp,Sm,N1,N2,N3,H,V=sp.symbols('Sp Sm N1 N2 N3 H V'); r3=sp.sqrt(3)
q=2*(Sp**2+Sm**2)
SP=sp.Rational(1,2)*((N2-N3)**2-N1*(2*N1-N2-N3)); SM=r3/2*(N3-N2)*(N1-N2-N3)
f={N1:(q-4*Sp)*N1,N2:(q+2*Sp+2*r3*Sm)*N2,N3:(q+2*Sp-2*r3*Sm)*N3,Sp:-(2-q)*Sp-3*SP,Sm:-(2-q)*Sm-3*SM,H:-(1+q)*H,V:3*V}
C=Sp**2+Sm**2+sp.Rational(3,4)*(N1**2+N2**2+N3**2-2*(N1*N2+N2*N3+N1*N3))-1
D=lambda F:sum(sp.diff(F,v)*f[v] for v in f)
def red(e,sub=()):   # reduce modulo the constraint (eliminate Sp^2)
    e=sp.together(sp.expand(sp.together(e.subs(dict(sub))))); n,d=sp.fraction(e)
    c=sp.expand(C.subs(dict(sub)))
    return sp.simplify(sp.rem(sp.expand(n),c,Sp)/d)
Z=lambda n,e:print(f"{n}: {e}",flush=True)
Z("constraint preserved C'-2qC... mod C",red(D(C)))
Z("VIII/IX (N1N2N3)'-3q N1N2N3",sp.simplify(D(N1*N2*N3)-3*q*N1*N2*N3))
Z("(H^3 V)'+3q H^3 V",sp.simplify(D(H**3*V)+3*q*H**3*V))
Z("(H^3 V N1N2N3)' (constant of motion)",sp.simplify(D(H**3*V*N1*N2*N3)))
Ok=1-Sp**2-Sm**2
Z("(H V)'-2 Omega_k H V",sp.simplify(D(H*V)-2*Ok*H*V))
z=[(N2,0),(N3,0)]
Z("II: Sp'-(3/2)N1^2(2-Sp)",red(D(Sp).subs(dict(z))-sp.Rational(3,2)*N1**2*(2-Sp),z))
Z("II: (Sm/(2-Sp))'",red(D(Sm/(2-Sp)).subs(dict(z)),z))
z=[(N1,0)]
Z("VI0/VII0: Sp'+2(1-Sp^2-Sm^2)(1+Sp)",red((D(Sp)+2*(1-Sp**2-Sm**2)*(1+Sp)).subs(dict(z)),z))
F=(sp.Rational(4,3)*Sm**2+(N2-N3)**2)/(N2*N3)
Z("VI0/VII0: Z-1'+(16/3)Sm^2(1+Sp)/(N2N3)",red((D(F)+sp.Rational(16,3)*Sm**2*(1+Sp)/(N2*N3)).subs(dict(z)),z))
Z("Z-1 - (4/3)(1-Sp^2)/(N2N3)",red(F-sp.Rational(4,3)*(1-Sp**2)/(N2*N3),z))
# Heinzle-Uggla: scale generator c=(1,1,1), G_ij=2*calG
cG=sp.Matrix([[0,-1,-1],[-1,0,-1],[-1,-1,0]]); c=sp.Matrix([1,1,1])
Z("c^2 w.r.t. 2 calG (expected -12)",(c.T*2*cG*c)[0])
b=sp.symbols('b1:4'); n=sp.symbols('n1:4'); g=cG.inv()
U=sum(g[i,j]*n[i]*n[j]*sp.exp(2*b[i]+2*b[j]) for i in range(3) for j in range(3))
Z("c.dU-4U (expected 0)",sp.simplify(sum(sp.diff(U,x) for x in b)-4*U))
# M=pi0 exp(-2 beta0), pi0=-12 V H, V=exp(3 beta0) -> M^3=-1728 H^3 V
B=sp.symbols('B'); Z("M^3+1728 H^3V",sp.simplify((-12*sp.exp(3*B)*H*sp.exp(-2*B))**3+1728*H**3*sp.exp(3*B)))
# golden ratio: type II transition u->1/(u-1) returns the same exponents
u=(1+sp.sqrt(5))/2; p=lambda u:[-u/(1+u+u*u),(1+u)/(1+u+u*u),u*(1+u)/(1+u+u*u)]
P=[sp.radsimp(sp.simplify(x)) for x in p(u)]; Z("golden Kasner exponents",(P,[sp.N(x,8) for x in P]))
# exact transition law p->p': ( -p1, p2+2p1, p3+2p1)/(1+2p1)
T=[-P[0]/(1+2*P[0]),(P[1]+2*P[0])/(1+2*P[0]),(P[2]+2*P[0])/(1+2*P[0])]
Z("after one transition minus permuted exponents (p3,p1,p2)",[sp.simplify(T[0]-P[2]),sp.simplify(T[1]-P[0]),sp.simplify(T[2]-P[1])])
