"""Flat space: Q=L(L-2)X/4-(L/2)u-V/2 satisfies Q_uv=-L Q/(4R^2). Exact monomials X=s^m, rational arithmetic."""
from fractions import Fraction as Fr
for L in (6,12,20,30):
    for m in (5,6,7,9):
        def Q(a,m): y=Fr(L-2,2)*(m-1)*a/(m+1); u=2*y/(m-2); V=(Fr(L*(L-2),2)*a-2*L*u-L*y)/m; return Fr(L*(L-2),4)*a-Fr(L,2)*u-V/2
        y=Fr(L-2,2)*(m-1)/Fr(m+1); u=2*y/(m-2); phx=(-2*u-2*y)/(m-1); ph=Q(m+phx,m-1)-m*Q(Fr(1),m); assert (m-1)*ph+L*Q(Fr(1),m)==0
print('exact')
