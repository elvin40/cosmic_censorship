# Checks for VACUUM_VERTEX.md. Run: ../.venv/bin/python check.py
import numpy as np, sympy as sp
from scipy.integrate import quad
# 1. Kasner: Ricci=0, homothety, Kretschmann
t,x,y,z,u=sp.symbols('t x y z u',positive=True); X=[t,x,y,z]
def curv(g):
    gi=g.inv(); n=4
    G=[[[sp.simplify(sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(n))/2) for c in range(n)] for b in range(n)] for a in range(n)]
    R=lambda a,b,c,d: sp.diff(G[a][b][d],X[c])-sp.diff(G[a][b][c],X[d])+sum(G[a][c][e]*G[e][b][d]-G[a][d][e]*G[e][b][c] for e in range(n))
    Rm=[[[[sp.simplify(R(a,b,c,d)) for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
    Ric=sp.Matrix(n,n,lambda b,d: sp.simplify(sum(Rm[a][b][a][d] for a in range(n))))
    return G,Rm,Ric
p=[-sp.Rational(1,3),sp.Rational(2,3),sp.Rational(2,3)]
g=sp.diag(-1,*[t**(2*q) for q in p])
G,Rm,Ric=curv(g); print('Kasner(-1,2,2)/3 Ric=0:',Ric==sp.zeros(4))
K=[t]+[(1-q)*w for q,w in zip(p,X[1:])]
Lg=sp.Matrix(4,4,lambda a,b: sp.simplify(sum(K[c]*sp.diff(g[a,b],X[c])+g[c,b]*sp.diff(K[c],X[a])+g[a,c]*sp.diff(K[c],X[b]) for c in range(4))))
print('L_K g = 2g:',sp.simplify(Lg-2*g)==sp.zeros(4))
gi=g.inv()
print('Kretschmann:',sp.simplify(sum(Rm[a][b][c][d]*Rm[e][f][h][i]*g[a,e]*gi[b,f]*gi[c,h]*gi[d,i] for a in range(4) for b in range(4) for c in range(4) for d in range(4) for e in [a] for f in [b] for h in [c] for i in [d])))
# 2. past cone of O=(0,0) at t: x_i = c_i int t^{-2p_i}/sqrt(sum c_j^2 t^{-2p_j}); affine + Raychaudhuri
def cone(c,T,p):
    w=lambda s: np.sqrt(sum(ci**2*s**(-2*q) for ci,q in zip(c,p)))
    k=6 # s=v^k removes the endpoint singularity
    I=lambda f: quad(lambda v: k*v**(k-1)*f(v**k),0,T**(1/k),epsabs=1e-13,epsrel=1e-12,limit=400)[0]
    return np.array([ci*I(lambda s,q=q: s**(-2*q)/w(s)) for ci,q in zip(c,p)]), I(lambda s:1/w(s))
def D2(th,T,p,h=1e-4): # area density wrt (theta,phi) at phi=0.7
    f=lambda a,b: cone((np.cos(a),np.sin(a)*np.cos(b),np.sin(a)*np.sin(b)),T,p)[0]
    m=np.array([T**q for q in p]); b=.7
    A=(f(th+h,b)-f(th-h,b))/(2*h)*m; B=(f(th,b+h)-f(th,b-h))/(2*h)*m
    return np.linalg.norm(np.cross(A,B))
P=(-1/3,2/3,2/3)
print('theta, T, n=1-dlogD/dlog(-lam), half|sigma|^2 = n-n^2+dn/dtau(residual form)')
for th in (.1,.5,1.0,1.5):
    for T in (1.,.1):
        e=1e-2; F=lambda s:(np.log(cone((np.cos(th),np.sin(th)*np.cos(.7),np.sin(th)*np.sin(.7)),s,P)[1]),.5*np.log(D2(th,s,P)))
        a,b=F(T*np.exp(e)),F(T*np.exp(-e)); m=(a[1]-b[1])/(a[0]-b[0]); print(th,T,round(1-m,6))
# 3. smooth pole: x1 = 3/4 t^{4/3} - C|y|^4+..., fit exponent; other u: exponents (1-p_i)/(1-p_j)
import mpmath as mp
for a in (1e-4,1e-6,1e-8):
    I1=mp.quad(lambda s: s**(mp.mpf(4)/3)/mp.sqrt(a*a+s*s),[0,a,10*a,1000*a,1]); I2=a*mp.quad(lambda v:3/mp.sqrt(a*a+v**6),[0,a**(1/3.),10*a**(1/3.),1])
    print('a',a,'y',mp.nstr(I2,8),'(3/4-x1)/y^4',mp.nstr((mp.mpf(3)/4-I1)/I2**4,8))
uu=sp.symbols('u',positive=True); q=1+uu+uu**2; pk=[-uu/q,(1+uu)/q,uu*(1+uu)/q]
print('ratios (1-p1)/(1-p3),(1-p2)/(1-p3),(1-p1)/(1-p2):',[sp.factor(sp.simplify((1-pk[i])/(1-pk[j]))) for i,j in((0,2),(1,2),(0,1))])
# 4. largest tangential rate: trapped ellipsoids. tr_S(K-rate)=(1-p(nu,nu))/t>= (1-p3)/t
# 5. twist mode: Bianchi II first order in n, coframe a1(dx+n y dz), a2dy, a3dz; Ric=O(n^2), *RR=O(n)
eps=sp.symbols('n'); 
p1=[-uu/q,(1+uu)/q,uu*(1+uu)/q]
for val in (1,2):
    pv=[sp.nsimplify(k.subs(uu,val)) for k in p1]
    e=sp.Matrix([[1,0,0,0],[0,t**pv[0],0,eps*y*t**pv[0]],[0,0,t**pv[1],0],[0,0,0,t**pv[2]]])
    g=(e.T*sp.diag(-1,1,1,1)*e).applyfunc(sp.expand)
    G,Rm,Ric=curv(g)
    lin=Ric.applyfunc(lambda f: sp.simplify(sp.diff(f,eps).subs(eps,0)))
    gi=g.inv(); sq=sp.sqrt(sp.simplify(-g.det()))
    low=[[[[sum(g[a,h]*Rm[h][b][c][d] for h in range(4)) for d in range(4)] for c in range(4)] for b in range(4)] for a in range(4)]
    from sympy import LeviCivita as LC
    from itertools import permutations
    s=0 # *RR = (1/2) eps^{abcd} R_ab^{ef} R_cdef
    for a,b,c,d in permutations(range(4)):
        for i in range(4):
            for j in range(4):
                s+=LC(a,b,c,d)/sq*Rm[i][j][a][b]*Rm[j][i][c][d]
    print('u',val,'p',pv,'linear Ric',lin==sp.zeros(4),'Pontryagin linear part ~',sp.simplify(sp.diff(sp.simplify(s),eps).subs(eps,0)),' Kretschmann~t^-4')
# 6. Raychaudhuri on the Kasner cone, equator: principal exponents of the frame displacements in tau=-log(-lam)
from fractions import Fraction as F
a=F(5,3); d1=(F(7,3)-F(1,3))/a; d2=(F(1,3)+F(2,3))/a; m=(d1+d2)/2; sig2=(d1-d2)**2/2
print('equator m',m,'n',1-m,'half|sigma_P|^2',sig2/2,'Riccati m^2-m+half sigma^2 =',m*m-m+sig2/2)
assert m*m-m+sig2/2==0
