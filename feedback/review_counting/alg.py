import sympy as sp
K,p,y,s,w=sp.symbols('K p y s w',positive=True);q=1-K;k=sp.sqrt(K)
dp=-p-p**2-2*p*y-y**2/K; dy=-y/q+K/q*p-2*p*y
# mass aspect g=mu/(1-mu) from galg in kss.py with R=1,R1=-p,Ph1=R1*theta/R=-p*w/k=-y/k
g=sp.simplify(-(k-q*y/k)**2/(-q*p-1)+q*(y/k)**2/(-p)); print('g =',sp.factor(g))
dg=sp.diff(g,p)*dp+sp.diff(g,y)*dy; print("g' =",sp.factor(sp.simplify(dg)),' | g\' on g=0 (solve y):')
W=y/p; print([sp.simplify(sp.factor(dg.subs(p,r))) for r in sp.solve(sp.numer(sp.together(g)),p)])
# closed form exact K=1/3 finite part and check of G
