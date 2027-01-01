"""The defining function g=s Re(sigma)-|sigma|^2+1 of the plane-wave set, and its derivatives along D+-."""
import sympy as sp
u,v,s=sp.symbols('u v s',real=True); r=u**2+v**2; Q=(u-s)**2+v**2
L=-(r+1)*(Q-1)/4; ph=-v*(u-s)                       # D+ ln|sigma|, D+ arg sigma
DP=[u*L-v*ph,v*L+u*ph,-s*((r-1)*Q+3*v**2-u**2-3)/4]
# D- from D+ by sigma -> -1/sigma
u1,v1=-u/r,v/r; r1=1/r; Q1=(u1-s)**2+v1**2; L1=-(r1+1)*(Q1-1)/4; ph1=-v1*(u1-s)   # D- ln|1/sigma|, D- arg(-1/sigma)=-D- arg sigma
DM=[-u*L1+v*ph1,-v*L1-u*ph1,-s*((r1-1)*Q1+3*v1**2-u1**2-3)/4]
X=[u,v,s]; D=lambda A,f:sum(a*sp.diff(f,x) for a,x in zip(A,X)); S=sp.factor
w=s*s; c=[sp.simplify(D(DP,DM[i])-D(DM,DP[i])+(-1+w/2)*(DP[i]-DM[i])) for i in range(3)]; print('commutator (checks the mapping):',c)
g=s*u-r+1
for n,f in(('g',g),('v',v),('s',s),('r',r),('g/|sigma|^2',g/r),('g/(1+|s|^2)',g/(1+r))): print(n,': D+ ln =',S(sp.simplify(D(DP,f)/f)),'; D- ln =',S(sp.simplify(D(DM,f)/f)))
Zp=sp.simplify(1-s/(u+sp.I*v)-1/(u+sp.I*v)**2)
zz=lambda a:sp.factor(sp.simplify(sp.expand(a*sp.conjugate(a))))
print('|Z+|^2=',zz(Zp)); print('|Z-|^2=',S(sp.expand((1+s*u-u**2+v**2)**2+(s*v-2*u*v)**2)))
