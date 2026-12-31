"""Checks for BUCKLING.md. Run: ../.venv/bin/python checks.py"""
import sympy as sp, numpy as np, itertools, sys
R=sp.Rational
# ---- 1 local rate against load, trace th and trace-free part s of k (units: remaining time)
rng=np.random.default_rng(0); p=rng.normal(size=(400000,3))*2; p.sort(1); th=p.sum(1); s=p-th[:,None]/3; b=th+np.sqrt(6*(s**2).sum(1)); lam=p[:,1]+p[:,2]-p[:,0]-1
print('1 min of lam-(b-3)/3 over samples (>=0):',(lam-(b-3)/3).min(),' max of lam-(th/3+4|s|/sqrt6-1) (<=0):',(lam-(th/3+4*np.sqrt((s**2).sum(1)/6)-1)).max())
u=sp.symbols('u',positive=True); D=1+u+u*u; k=[-u/D,(1+u)/D,u*(1+u)/D]
print('1 Kasner: b-1-sqrt6|s| with |s|^2-2/3 =',sp.simplify(sum((q-R(1,3))**2 for q in k)-R(2,3)),' lam=',sp.simplify(k[1]+k[2]-k[0]-1),'=-2p1')
q=[R(-1,7)]*21+[R(1,7)]*28; print('1 D=50: sum p, sum p^2',sum(q),sum(x*x for x in q),' trace-free^2',sum((x-R(1,49))**2 for x in q),' largest rate',2*max(q)-min(q)-1)
# ---- 2 transport spectrum lam_loc - alpha.c
P=[R(-1,3),R(2,3),R(2,3)]; c=[1-x for x in P]; l0=P[1]+P[2]-P[0]-1
print('2 Kasner rates >= 0:',sorted([(str(l0-sum(a*b for a,b in zip(al,c))),al) for al in itertools.product(range(5),repeat=3) if l0-sum(a*b for a,b in zip(al,c))>=0],reverse=True))
# ---- linearized Ricci
def ricci(g,X):
    n=len(X); gi=g.inv(); G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
    return sp.Matrix(n,n,lambda b,c:sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(n)) for a in range(n)))
e=sp.symbols('e'); T,x,r,f=sp.symbols('T x r f',positive=True); w=sp.sqrt(T*T-r*r)
# flat space, twist field phi=1/w: h=2 dx A, A=(T/w-1)dphi ; weight of h = 1 -> rate 1
g=sp.diag(-1,1,1,r*r)+e*(T/w-1)*sp.Matrix(4,4,lambda i,j:int({i,j}=={1,3}))
Q=ricci(g,[T,x,r,f]).applyfunc(lambda z:sp.simplify(sp.diff(z,e).subs(e,0))); print('3 flat space, h=2dx(T/w-1)dphi: linearized Ricci zero:',Q==sp.zeros(4),' singular at T=r (light cone)')
# ---- 4 g_j at the centre
for j in (1,2,3,4):
    a=-sp.sqrt(2-R(1,j)); px=a/(2-a); ex=px*(1-px); et=-ex/2
    print('4 g_%d: p_x %.6f e_x %.6f e_perp %.6f (1/4 is the border) true rate %.6f; local rate, real part %.6f'%(j,px,ex,et,-2*px,2*(.5+max(0,.25-float(et))**.5)-px-1))
# curvature check for j=2: metric S^2a dx^2+S^-2a[W^2 dphi^2 - j^2 2^(2/j) S^(2a^2) du dv]
def riem_perp(j,u0=1.0,mp=__import__('mpmath')):
    mp.mp.dps=40; a=-mp.sqrt(2-mp.mpf(1)/j); X=sp.symbols('U V x f'); U,V=X[:2]; A=sp.Float(str(a),40); S=U**j+V**j; W=V**(2*j)-U**(2*j); C=sp.Float(str(j*j*mp.mpf(2)**(mp.mpf(2)/j)),40)
    # Jacobi field of the Killing vector d_x along the axis and conjugate check through e_x: |d_x| ~ s^p, ds^2=C S^(2a^2-2a) du dv
    ph=float(j*a); pr=float(j*(a*a-a)+1); return ph/pr
print('4 exponent of |d_x| in proper time on the axis, j=1..3:',[round(riem_perp(j),6) for j in (1,2,3)])
# ---- 5 same tidal tensor, two congruences
for pp in ([R(-1,3),R(2,3),R(2,3)],[R(-1,3),R(1,3),R(1,3)],[R(4,3),R(1,3),R(1,3)]): print('5 p',pp,'tidal',[x*(1-x) for x in pp],'local rate',max(sum(pp)-2*x-1 for x in pp))
# ---- 6 solvable wave equation u_tt-Lap u=M u/t^2, rates lam=-l-beta-2n
z=sp.symbols('z'); 
for l,n in ((0,0),(2,0),(2,1),(3,1)):
    be=R(-3,2)  # beta_-=1/2-sqrt(1/4+M) -> M=be(be-1)
    M=be*(be-1); t,rr=sp.symbols('t r',positive=True); mu=l+be+2*n; aa=(l-mu+be)/2; bb=(l-mu+1-be)/2; cc=l+R(3,2)
    ph=sum(sp.rf(aa,i)*sp.rf(bb,i)/sp.rf(cc,i)/sp.factorial(i)*(rr/t)**(2*i) for i in range(n+1)); U=t**(mu-l)*rr**l*ph
    print('6 l',l,'n',n,'M',M,'rate',-mu,'residual',sp.simplify(sp.diff(U,t,2)-sp.diff(U,rr,2)-2*sp.diff(U,rr)/rr+l*(l+1)*U/rr**2-M*U/t**2))
# ---- 7 twist of K on Kasner; twist-free K gives closed K/K^2
t,x,y,zz=X=sp.symbols('t x y z',positive=True); K=[t]+[ci*xi for ci,xi in zip(c,X[1:])]; g=sp.diag(-1,*[t**(2*q) for q in P]); Kd=[sp.simplify(g[i,i]*K[i]) for i in range(4)]
d=lambda i,j:sp.diff(Kd[j],X[i])-sp.diff(Kd[i],X[j]); tw=[sp.simplify(Kd[i]*d(j,m)+Kd[j]*d(m,i)+Kd[m]*d(i,j)) for i,j,m in itertools.combinations(range(4),3)]; print('7 K^dK on Kasner:',tw)
# scalar operator: quotient first-order term against -2 K_i/K^2, random 3d metric exp(2tau)*ghat(y)
ta,y1,y2=Y=sp.symbols('tau y1 y2'); gh=sp.Matrix([[-2-y1**2,y2,y1*y2],[y2,1+y1**2,y1],[y1*y2,y1,3+y2**2]]); gi=gh.inv(); B=gi[1:,1:].inv()*gi[1:,0]; print('7 identity (ghat^ij)^-1 ghat^tau j = -ghat_tau i/ghat_tau tau:',sp.simplify(B+gh[1:,0]/gh[0,0])==sp.zeros(2,1))
# ---- 8 flat sigma model, second variation: L=-Lap_H3+2cos2F/sinh^2, v1=sinF... >0, L v1=v1
h=sp.symbols('h',positive=True); rho=sp.tanh(h); F=2*sp.atan(rho); v=(2*rho/(1+rho**2))*sp.sqrt(1-rho**2)
E1=sp.diff(sp.sinh(h)**2*sp.diff(F,h),h)-sp.sin(2*F); L=-sp.diff(sp.sinh(h)**2*sp.diff(v,h),h)/sp.sinh(h)**2+2*sp.cos(2*F)*v/sp.sinh(h)**2-v
print('8 residuals of the background and of L v1=v1:',[max(abs(sp.N(q.subs(h,R(i,3)),30)) for i in range(1,7)) for q in (E1,L)])
