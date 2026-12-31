"""Exact check of the commuted equation: d/ds of W(a th+z), leading coefficient (m+1)a-m, no U_m left in F_m, total derivative count <= m-1, zeta linear; N_t identity; D(1/(1+a))."""
import sympy as sp
a,z,W=sp.symbols('a z W');U=sp.symbols('U0:8');s_=lambda f:sp.expand(sp.diff(f,W)*W*(a-1)+sp.diff(f,a)*(1+a)*(U[0]**2-a)+sp.diff(f,z)*(-a*z-U[0])+sum(sp.diff(f,U[i])*U[i+1] for i in range(7)))
G=sp.expand(W*(a*U[0]+z)) # D U_0
for m in range(1,7):
    G=sp.expand(s_(G)+W*(a-1)*U[m])  # D U_m = d_s(D U_{m-1}) + W_s U_m
    F=sp.expand(G-W*((m+1)*a-m)*U[m]);P=sp.Poly(F,*U,z)
    cnt=max(sum(i*e for i,e in enumerate(mon[:8])) for mon in P.monoms());print(m,'U_m in F:',F.has(U[m]),'count',cnt,'zeta degree',P.degree(z),'theta degree',max(sum(mon[:8]) for mon in P.monoms()))
N=1/(1+a);th=U[0];Na=sp.diff(N,a)
Nt=Na*W*(1+a)*(a-z**2)-(1-W)*Na*(1+a)*(th**2-a)   # N_t=DN-(1-W)N_s, Da=W(1+a)(a-z^2)
print('N_t identity',sp.simplify(Nt-(-(1-N)+(1-W)*N*th**2+W*N*z**2)))
