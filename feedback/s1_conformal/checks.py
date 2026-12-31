"""Bookkeeping checks for S1_CONFORMAL.md (powers of r only; not a proof)."""
import sympy as sp
from fractions import Fraction as F
# 1. Minkowski: hyperboloid t=sqrt(a^2+r^2), x=1/r. Outgoing cone from x=eps meets scri after retarded time a^2 eps/2
a,x=sp.symbols('a x',positive=True)
u=sp.sqrt(a**2+1/x**2)-1/x
print('u on hyperboloid:',sp.series(u,x,0,4))
assert sp.limit(u/x,x,0)==a**2/2
# conformal metric r^-2(-du^2-2du dr) = -x^2 du^2+2du dx : regular, scri null
# 2. NP radial equations, Newman-Unti gauge (kappa=eps=pi=0, tau=abar+beta). phys = x^p * regular.
# D=-x^2 d_x, so for f=x^p fhat (after the rho=-x+x^3 rhohat term is absorbed) source weight must be >= p+2.
p=dict(rh=3,sg=2,lm=1,mu=1,al=1,be=1,ga=2,nu=1,ta=3,xi=1,om=1,X=3,U=0,P0=5,P1=4,P2=3,P3=2,P4=1)
S={ # sources after removing the -x*f part that fixes the exponent p
 'rh':['sg sg','rh rh'],'sg':['rh sg','P0'],'ta':['rh ta','sg ta','P1'],
 'al':['rh al','sg be','sg al'],'be':['rh be','sg al','P1'],'ga':['ta al','ta be','P2'],
 'lm':['rh lm','sg mu'],'mu':['rh mu','sg lm','P2'],'nu':['ta mu','ta lm','P3'],
 'xi':['rh xi','sg xi'],'om':['rh om','sg om','ta'],'X':['ta xi'],'U':['ta om','ga']}
hom=dict(rh=2,sg=2,ta=1,al=1,be=1,ga=0,lm=1,mu=1,nu=0,xi=1,om=1,X=0,U=0) # power of the homogeneous solution
for f,T in S.items():
  for t in T:
    w=sum(p[q] for q in t.split()); assert w>=hom[f]+2,(f,t,w)   # integrable from scri: regular in x
assert not any('P4' in t for T in S.values() for t in T)
print('radial system regular from scri; Psi4 absent from every radial source')
# 3. boosted cells: s=lam=v^(1/2) at fixed d. |Psi_n| = v^(n-5) B_n. scaled size s^2 lam^(2-n)|Psi_n|
for n in range(5):
  e=F(1)+F(2-n,2)+(n-5); print('n',n,'scaled size v^',e,' allowed growth of B_n: v^',-e); assert -e==3-F(n,2)
# 4. one step v -> M v, linear field with regular limit at scri: sup size M^e; L2 patch average costs at most M^(1/2)
print('worst linear L2 factor M^',max(F(1)+F(2-n,2)+(n-5) for n in range(5))+F(1,2))
# 5. photon rocket of S1_SCRI: n=rapidity, rest mass e^-3n, size e^-n, v~e^n (proper acceleration 1)
print('curvature in rest frame ~ e^',-3+3,'; r_Bondi^3|Psi2| ~ e^',3,'; cell size^2*curv at fixed d ~ v')
