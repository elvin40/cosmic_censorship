"""Algebra of Theorem 2: constant rank of the Bianchi symbol at both roots, separation of half-waves, threshold numbers.
Run: ../.venv/bin/python algebra.py"""
import numpy as np, sympy as sp
rng=np.random.default_rng(7)
B=[]
for _ in range(40):
    X=rng.normal(size=(4,)*4); X=X-X.transpose(1,0,2,3); X=X-X.transpose(0,1,3,2); X=X+X.transpose(2,3,0,1)
    B.append((X-(X+X.transpose(0,2,3,1)+X.transpose(0,3,1,2))/3).ravel())
U,s,V=np.linalg.svd(np.array(B)); B=V[:20]; W4=B.reshape(-1,4,4,4,4)
def Z(p,gi):
    R=[]
    for W in W4:
        t=np.einsum('e,abcd->eabcd',p,W); c=t+t.transpose(1,2,0,3,4)+t.transpose(2,0,1,3,4)
        R.append(np.r_[c.ravel(),np.einsum('a,abcd->bcd',gi@p,W).ravel(),np.einsum('ac,abcd->bd',gi,W).ravel()])
    return np.array(R).T
def roots(gi,eta):
    a=gi[0,0]; b=2*gi[0,1:]@eta; c=eta@gi[1:,1:]@eta; d=np.sqrt(b*b-4*a*c); return (-b+d)/2/a,(-b-d)/2/a
worst=9; rk=set(); nspace=0; mg=9
for n in range(3000):
    A=np.eye(4)+.45*rng.normal(size=(4,4)); g=A.T@np.diag([-1.,1,1,1])@A; gi=np.linalg.inv(g)
    if gi[0,0]>-.1 or np.linalg.eigvalsh(g[1:,1:]).min()<.1 or abs(g).max()>5 or abs(gi).max()>10: continue   # compact set of metrics, slices spacelike, d_tau arbitrary
    nspace+=g[0,0]>0
    eta=rng.normal(size=3); eta/=np.linalg.norm(eta)
    for l in roots(gi,eta):
        sv=np.linalg.svd(Z(np.r_[l,eta],gi),compute_uv=False); rk.add(int((sv>1e-9).sum())); worst=min(worst,sv[17]/sv[0])
    mg=min(mg,abs(np.subtract(*roots(gi,eta))))
print('1. rank of Bianchi+divergence+trace symbol on the 20-dim space, both roots:',rk,'(18 = kernel dimension 2); least relative nonzero singular value %.1e; d_tau spacelike in %d cases; min |l+ - l-| = %.2f'%(worst,nspace,mg))
# conormal of N: root l=0 occurs where d_tau is null/spacelike
g=np.diag([-1.,1,1,1]); g[0,3]=g[3,0]=1.; g[0,0]=0.; gi=np.linalg.inv(g); r=roots(gi,np.array([0,0,1.]))
print('   on N (d_tau null) the roots are',r,'; ranks',[np.linalg.matrix_rank(Z(np.array([l,0,0,1.]),gi),tol=1e-9) for l in r])
print('2. thresholds, exact'); u=sp.symbols('u',positive=True); D=1+u+u**2; k,kap,sg=sp.symbols('k kappa sigma')
om=1-(k-sp.Rational(1,2))*(1-kap); sc=kap/(1-kap)-sp.Rational(1,2)
print('   omega(2+sigma_c) =',sp.simplify(om.subs(k,2+sc)),'| d omega/d sigma =',sp.factor(sp.diff(om.subs(k,2+sg),sg)))
print('   Kasner: sigma_c - (u+u^2-1/2) =',sp.simplify(sc.subs(kap,(u+u**2)/D)-(u+u**2-sp.Rational(1,2))))
for n,kk in [('Kasner u=1',sp.Rational(2,3)),('Kasner u=2',sp.Rational(6,7)),('Kasner u=3',sp.Rational(12,13))]:
    c=sc.subs(kap,kk); print('   %-11s sigma_c=%s; omega at sigma_c-1/2, sigma_c, sigma_c+1/2:'%(n,c),[om.subs({k:2+c+d,kap:kk}) for d in (-sp.Rational(1,2),0,sp.Rational(1,2))])
print('   Kasner u=1: omega(3)=%s (sigma=1), omega(4)=%s (sigma=2)'%(om.subs({k:3,kap:sp.Rational(2,3)}),om.subs({k:4,kap:sp.Rational(2,3)})))
def F(e,c):  # roots of det[mu(mu-1)-2 e mu J-(e-J)M]=0, M=diag(e+c,e-c)
    m=sp.symbols('m'); J=sp.Matrix([[0,-1],[1,0]]); best=[]
    for s in (1,-1):
        P=(m*(m-1)*sp.eye(2)-2*e*m*s*J-(e*sp.eye(2)-s*J)*sp.diag(e+c,e-c)).det()
        best.append(min(re for re in [float(sp.re(z)) for z in sp.Poly(P,m).nroots()] if re>.5+1e-9))
    return best
for e,c in [(1,.3),(1,.9*2**-.5),(2,.6*2/5**.5)]:
    for R in F(sp.nsimplify(e),sp.Float(c)): kb=1/3+1/(3*R); print('   F(%g,%.4f): min Re mu=%.5f kappa=%.5f sigma_c=%.4f'%(e,c,R,kb,kb/(1-kb)-.5))
print('3. waves that depend on (t,x3) only: psi_TT+psi_T/T=psi_zz, |psi|~T^{-1/2}; norm in zeta=z/T')
from scipy.special import hankel1
K=1e5; T=np.array([1,1e-2])
for kk in (.8,1.,1.2,3.,4.):
    v=.5*np.log(abs(hankel1(0,K*T))**2*(K*T)**(2*kk)/T); print('   k=%.1f: rate in log(1/s), 1-kappa=1/3: %+.4f; -(k-1)/3 = %+.4f; general packets 1-(k-1/2)/3 = %+.4f'%(kk,(v[1]-v[0])/np.log(1e2)/3,-(kk-1)/3,1-(kk-.5)/3))
