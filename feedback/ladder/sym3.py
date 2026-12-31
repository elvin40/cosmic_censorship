"""linearization of the exact transition (4.8), of the plateau (4.6), gauge invariance, all from the full first-order system in conformal gauge"""
import sympy as sp
z,k=sp.symbols('z k'); s3=sp.sqrt(3); R=sp.Rational
U,U1,L,L1,B,B1=v=sp.symbols('U U1 L L1 B B1')
# background: u_q=z/s3, u_x=-1, om_q=u_q, om_x=-1, ph_q=z, ph_x=-1/s3, e^{2l}=4/3, z_q=(2/s3)(1-z^2)
uq,ux,pq,px=z/s3,-1,z,-1/s3; zq=2/s3*(1-z**2)
# Phi=s3(B+U); perturbations ~ e^{k x}
P,P1=s3*(B+U),s3*(B1+U1); W,W1=U+L,U1+L1
U2=k**2*U-4*(uq*U1-ux*k*U)-R(4,3)*2*L                                             # u_qq-u_xx+2(u_q^2-u_x^2)=-e^{2l}
P2=k**2*P-2*(uq*P1+pq*U1-ux*k*P-px*k*U)
W2=k**2*W+2*(uq*U1-ux*k*U)+R(8,3)*L-2*(pq*P1-px*k*P)
C1=sp.expand(U2+k**2*U+2*uq*U1+2*ux*k*U-2*(uq*W1+uq*U1+ux*k*W+ux*k*U)+2*(pq*P1+px*k*P))
C2=sp.expand(k*U1+uq*k*U+ux*U1-(uq*k*U+ux*W1)-(uq*k*W+ux*U1)+pq*k*P+px*P1)
L2=sp.expand(W2-U2); B2=sp.expand(P2/s3-U2)
D=L-R(3,2)*k*B; D1=L1-R(3,2)*k*B1; D2=L2-R(3,2)*k*B2
E=sp.expand(D2+2*uq*D1-((k-1)**2+R(5,3))*D)
row=lambda e:[sp.simplify(sp.expand(e).coeff(x)) for x in v]; M=sp.Matrix([row(C1),row(C2)]); a,b=sp.symbols('a b')
s=sp.solve([sp.together(e) for e in (sp.Matrix([row(E)])-sp.Matrix([[a,b]])*M)],[a,b],dict=True); print('(4.8) = a*C1+b*C2 with',s)
i1=sp.expand(D2-k**2*D-((1-k/2)*(L2-k**2*L)-R(4,3)*k*D)); i2=sp.expand((k-2)/2*(L2-k**2*L)+(8-2*k)/3*D-2*uq*D1)
for n,e in (('identity 1',i1),('identity 2',i2)): print(n,sp.solve([sp.together(x) for x in (sp.Matrix([row(e)])-sp.Matrix([[a,b]])*M)],[a,b],dict=True))
# constraints propagate / are independent for which k ; det of (C1,C2,D,D1) + gauge
print('rank test, minors of [C1;C2] :',[sp.factor(M[:,[i,j]].det()) for i,j in ((0,1),(2,3),(4,5),(1,3),(2,4))])
# physical content: is (U,..)->(D,D1) on ker C onto, with kernel = gauge?  det of 6x6 [C1,C2,D,D1,B,B1]
Z=sp.Matrix([row(e) for e in (C1,C2,D,D1,B,B1)]); print('det[C1,C2,D,D\',B,B\'] =',sp.factor(Z.det()))
