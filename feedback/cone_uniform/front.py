"""Ratio delta mu / D on the two plateaus of the exact transition, from the linearized constraints (notation of ladder/sym3.py). Waves D ~ exp(k xi + M q); Y=cosh(y)^(1/2) D, y=2q/sqrt3, Y ~ exp(+-m y)."""
import sympy as sp
k,m,z=sp.symbols('k m z'); s3=sp.sqrt(3); R=sp.Rational
def ratio(z0,sg):
    U,L,B=v=sp.symbols('U L B'); M=(2/s3)*sg*m-z0/s3*1            # cosh^(1/2) ~ exp(|q|/s3): D=Y*exp(-z0 q/s3)
    P=s3*(B+U); W=U+L; uq,ux,pq,px=z0/s3,-1,z0,-1/s3
    U2=k**2*U-4*(uq*M*U-ux*k*U)-R(4,3)*2*L
    C1=U2+k**2*U+2*uq*M*U+2*ux*k*U-2*(uq*M*W+uq*M*U+ux*k*W+ux*k*U)+2*(pq*M*P+px*k*P)
    C2=k*M*U+uq*k*U+ux*M*U-(uq*k*U+ux*M*W)-(uq*k*W+ux*M*U)+pq*k*P+px*M*P
    A=sp.Matrix([[sp.expand(c).coeff(x) for x in v] for c in (C1,C2)]); n=A[0,:].cross(A[1,:]); D=n[1]-R(3,2)*k*n[2]; dmu=-R(3,4)*(-2*k*n[0]-2*z0/s3*M*n[0]-2*n[1]*(1-R(1,3)))
    return sp.simplify(dmu/D),
disp=R(3,4)*((k-1)**2+2)
a=ratio(-1,1)[0]; b=ratio(1,1)[0]; c=ratio(1,-1)[0]
g=sp.simplify(b/a); print('transmitted: (dmu/D)(z=1)/(dmu/D)(z=-1) =',sp.factor(g))
for K in (R(1,3),R(3,2),R(-2,1),R(3,1),R(1,1)):
    mm=sp.sqrt(disp.subs(k,K)); val=g.subs(k,K).subs(m,mm); print(' k=',K,' m=%.4f'%mm,' ratio %.6f'%sp.N(val),' -(m-3/2)/(m+3/2)= %.6f'%sp.N(-(mm-R(3,2))/(mm+R(3,2))))
