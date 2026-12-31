# r-weight bookkeeping for Theorem 1. p = pointwise decay; B = beta: r^3 beta in L2_v ('b' marks one L2_v factor)
p=dict(eta=1,etab=2,chih=2,chibh=1,trchi=1,trchib=1,Y=3,dOtrchi=3,rho=3,beta=3,betab=2,D=1,zeta=1)
w=lambda s:sum(p[x] for x in s.split())
# transport in v: d_v(r^P phi)=r^P F ; need weight(F)-P>=2, or >=1 if F contains one beta (r^-1 * L2_v is L1_v)
v={'chibh':['D etab','trchib chih','etab etab'],'trchib':['rho','D etab','etab etab'],
 'eta':['trchi etab','chih etab','beta'],'Y':['D chih chih','chih chih eta','trchi chih etab','trchi beta'],
 'mu':['dOtrchi etab','trchi D etab','chih D eta','D chih eta','beta eta','trchi rho','chih D etab','trchib chih chih','zeta beta','chih etab etab','D chih etab']}
P=dict(p,mu=2,mub=3)
for f,T in v.items():
  for t in T:
    m=w(t)-P[f]; assert m>=(1 if 'beta' in t.split() else 2),(f,t,m)
# transport in u (short interval): need weight(F)>=P
u={'chih':['D eta','trchi chibh','trchib chih','eta eta'],'trchi':['D eta','rho','trchi trchib','eta eta'],
 'etab':['trchib eta','chibh eta','betab'],'trchib':['trchib trchib','chibh chibh'],
 'mub':['trchib D eta','chibh D eta','D trchib eta','D chibh eta','trchib rho','chibh D eta','trchi chibh chibh','zeta betab','betab etab','chibh eta eta']}
for f,T in u.items():
  for t in T: assert w(t)>=P[f],(f,t)
# energy, pair A (r^4: beta on C, rho on T) and pair B (r^2: rho on C, betab on T).
# d_u eq. on C with normalized unknown r^q in L2_v: r^q F must be r^{-1}*bounded, or contain beta/chibh*same unknown
for t in ['chih betab','eta rho','D chih chibh','eta chih chibh']: assert w(t)-3>=1,t              # d_u beta
for t in ['zeta betab','eta betab','chibh D eta','chibh eta eta','trchi chibh chibh']: assert w(t)-2>=1,t  # d_u rho
for t in ['zeta beta','etab beta','chih D etab','chih etab etab','trchib chih chih']: assert w(t)-3>=(1 if 'beta' in t.split() else 2),t # d_v rho
for t in ['chibh beta','etab rho','D chih chibh','eta chih chibh']: assert w(t)-2>=(1 if 'beta' in t.split() else 2),t   # d_v betab
print('all weights consistent')
# boosted local criterion: lam^2=e v/d, s=v/lam; exponents of v of the scaled cone data (must be negative)
from fractions import Fraction as Q
lam=s=Q(1,2)
for n,e in dict(rho=2*s-3,beta=lam+2*s-Q(7,2),betab=-lam+2*s-2,alphab=-2*lam+2*s-1,chih=lam+s-2,chibh=-lam+s-1).items(): print(n,e); assert e<0
