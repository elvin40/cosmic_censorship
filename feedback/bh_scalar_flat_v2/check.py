"""Checks for BH_SCALAR_FLAT_V2.md. Run: uv run --no-project --with sympy python check.py (also run ../bh_scalar_flat/check.py)"""
import sympy as sp
# 1. weights: first pass (kap=beta+1-eta), any beta in (1,2)
for b in (1.02,1.2,1.51,1.74,1.76,1.98):
    e=1e-5; eta=min(b-1,.5)/4; k=b+1-eta; m=k-1.5           # order of psi at the Kerr face after the first pass
    assert k>b and k-1<b and .5<m<1.5 and 0<b-m<1           # Lemma 4.2, Lemma 4.1
    bp=min(b,1.25); assert 0<bp-(.5+e/2)<1 and bp+3-e>b+2   # first application of Lemma 4.1
    assert k+m>2+e and 2*b+2>4                              # G admitted by H1 Cor 11.49 / Prop 11.37
    assert 2*k>4+e                                          # final G at the Kerr face
    assert (2*b+2>5+2*e)==(b>1.5)                           # final G at time-like infinity: beta>3/2
print('1 weights: ok')
# 2. leading late-time profile of degree -3 in Minkowski space, on the slab t_*=T: size of the r^{-1-j} coefficients
t,r,T,D=sp.symbols('t r T D',positive=True)
f=D*t/(t**2-r**2)**2
assert sp.simplify(-sp.diff(f,t,2)+sp.diff(f,r,2)+2/r*sp.diff(f,r))==0
x=sp.symbols('x',positive=True); F=f.subs(t,T+r); s=sp.series(sp.together(F.subs(r,1/x)),x,0,5).removeO()
co=[sp.factor(s.coeff(x,j)) for j in range(5)]; print('2 coefficients of r^0..r^-4 of phi at t_*=T:',co)
for j in range(1,5):
    if co[j]!=0: assert sp.degree(sp.Poly(sp.expand(co[j]*T**5),T),T)-5==j-3   # coefficient of r^{-1-(j-1)} is T^{-2+(j-1)}
# 3. the stress (d_1 phi)^2, d_1 = d_{t_*}-d_r/2 : coefficient of r^{-2-j} is T^{-6+j}
Fg=f.subs(t,t+r); d1=(sp.diff(Fg,t)-sp.diff(Fg,r)/2).subs(t,T)
s2=sp.series(sp.together((d1**2).subs(r,1/x)),x,0,6).removeO()
for j in range(2,6):
    c=sp.Poly(sp.expand(s2.coeff(x,j)*T**9),T); assert c.degree()-9==-6+(j-2)
print('3 stress on the slab: coefficient of r^-2-j is T^(-6+j): ok')
# 4. symmetry argument: an orthogonal map diagonal +-1 that fixes a vector with nonzero entries is the identity
import itertools
assert [e for e in itertools.product((1,-1),repeat=3) if all(a*b==b for a,b in zip(e,(1,2,3)))]==[(1,1,1)]; print('4 ok')

# 5. sizes on t_* ~ T in the weights of H1 WITHOUT translation of time: phi=T^-3 Phi(R), h=T^-6 H(R)/R, d phi ~ T^-4
for b in (1.51,1.98):
    ep=1e-4; assert b-3<0 and (5+ep)-8<0 and (4+ep)-8<0 and (3+ep)-6<0
# general decay exponent bb of phi: stress order 2bb+2 against 5+ep, metric (energy in the tail)/r: order 2bb against 3+ep
bb=1.51; assert 2*bb+2>5+1e-4 and 2*bb>3+1e-4
print('5 sizes: ok')
