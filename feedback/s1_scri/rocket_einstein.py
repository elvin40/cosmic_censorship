# g = flat + (2M(t,r)/r) dt^2 along retarded cones of an accelerated worldline (t = proper time, a(t) = acceleration along th=0)
from sympy import *
t,r,th,ph=symbols('t r theta phi'); a=Function('a')(t); M=Function('M')(t,r)
x=[t,r,th,ph]
# frame (u,e,p,q): dx = u dt + k dr + r dk, k=u+cos e+sin(cosph p+sinph q); du=a e dt, de=a u dt
c,s=cos(th),sin(th)
E=[Matrix([1+r*a*c, r*a, 0,0]), Matrix([1,c,s*cos(ph),s*sin(ph)]), Matrix([0,-r*s,r*c*cos(ph),r*c*sin(ph)]), Matrix([0,0,-r*s*sin(ph),r*s*cos(ph)])]
eta=diag(-1,1,1,1)
flat=Matrix(4,4,lambda i,j: simplify((E[i].T*eta*E[j])[0])); g=flat.copy(); g[0,0]+=2*M/r
print('flat',flat)
gi=simplify(g.inv())
G=[[[simplify(sum(gi[i,l]*(diff(g[l,j],x[k])+diff(g[l,k],x[j])-diff(g[j,k],x[l])) for l in range(4))/2) for k in range(4)] for j in range(4)] for i in range(4)]
def ric(j,k): return sum(diff(G[i][j][k],x[i])-diff(G[i][j][i],x[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(4)) for i in range(4))
R=Matrix(4,4,lambda j,k: simplify(ric(j,k)))
Rs=simplify(sum(gi[i,j]*R[i,j] for i in range(4) for j in range(4)))
Ein=simplify(R-g*Rs/2)
# null frame: K=d_r (outgoing), N ingoing with g(K,N)=-1, unit angular vectors orthogonal to both
K=Matrix([0,1,0,0]); 
e2=Matrix([0,0,1/r,0]); e3=Matrix([0,0,0,1/(r*s)])
# N = A d_t + B d_r + C d_th
A,B,C=symbols('A B C'); N=Matrix([A,B,C,0])
ip=lambda X,Y:(X.T*g*Y)[0]
sol=solve([ip(K,N)+1, ip(N,e2), ip(N,N)],[A,B,C],dict=True)[0]; N=simplify(N.subs(sol)); print('N',N.T)
T=lambda X,Y: factor(simplify((X.T*Ein*Y)[0]))
for n,X,Y in [('KK',K,K),('KN',K,N),('NN',N,N),('K2',K,e2),('N2',N,e2),('22',e2,e2),('33',e3,e3),('23',e2,e3),('N3',N,e3)]: print('8piT_'+n,'=',T(X,Y))
