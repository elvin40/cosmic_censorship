"""f(g)=-H dg/ds on the stored solutions (from logs/core1.log) against (a) a law dg/ds=F(g) without H, (b) the hyperbola U|V|=const: f=4 sqrt3 g^1.5/c, c=Z/H. Extra check: kappa against 1-2 log(2+sqrt3)/H... usage: law.py"""
import re,numpy as np
T={};nm=None
for L in open('logs/core1.log'):
    m=re.match(r'solution (\w+) H ([\d.]+)',L)
    if m: nm,H=m[1],float(m[2]); continue
    m=re.match(r"  g ([\d.]+) lam [\d.]+ g' (-?[\d.]+)",L)
    if m and nm: T[round(float(m[1]),2),nm]=(H,float(m[2]))
c=2.08; N=['4','5','6A','6B','7']; print('   g  | -g\' for solutions 4 5 6A 6B 7 | H|g\'| | hyperbola')
for g in sorted({k[0] for k in T}): print('%.2f |'%g,' '.join('%.4f'%-T[g,n][1] if (g,n) in T else '  -   ' for n in N),'|',' '.join('%.3f'%(-T[g,n][0]*T[g,n][1]) if (g,n) in T else '  -  ' for n in N),'| %.3f'%(4*3**.5*g**1.5/c))
