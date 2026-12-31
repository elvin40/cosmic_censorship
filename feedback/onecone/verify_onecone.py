"""Exact verification (rational arithmetic) of the three computer steps of Theorem 1 in ONECONE.md. No use of the code that found the certificate.
 1. Phi >= c1 kappa E + c2 E^2 (storage function, W4_PROOF.md 4.2-4.4, mu=1).  2. Lemma 2 (two small matrices).  3. Final arithmetic for A0=33/2000."""
import json,sys
from sympy import *
R=Rational;rho=symbols('rho');names='U b g P e m s0 s1'.split();f={n:Symbol(n) for n in names};U,b,g,P,e,m,s0,s1=[f[n] for n in names]
dot={U:g-U,b:U-2*b,P:(g-U)**2-P,e:-g**2-e,m:U**2-3*m,s0:g**2-3*s0,s1:g**2-2*s1}
def psd(M):
    A=[[R(x) for x in r] for r in M];n=len(A);assert all(A[i][j]==A[j][i] for i in range(n) for j in range(n))
    for i in range(n):
        assert A[i][i]>0
        for j in range(i+1,n):
            c=A[j][i]/A[i][i];A[j]=[x-c*y for x,y in zip(A[j],A[i])]
C=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'qcert_1_3o20_1o5.json'));c1,c2,mu=R(C['c1']),R(C['c2']),R(C['mu']);co={k:R(v) for k,v in C['F'].items()}
mk=lambda s:prod([Symbol(t.split('^')[0])**int((t.split('^')+['1'])[1]) for t in s.split()])
F=[sum(v*mk(k[2:]) for k,v in co.items() if k[0]==str(j)) for j in(0,1)]+[P**2];F[0]+=P*s0;F[1]+=2*P*s1
fl=lambda W:sum(diff(W,x)*y for x,y in dot.items())
# integrand D of Phi_mu = mu E^2 + int D : P(S0+2S1)/d^2 + LM - L^2/2 + (3/2-mu)e^2 - 2PJB/d^3 + P^2/d^2, L=e+U^2
D=[P*s0+(e+U**2)*m-(e+U**2)**2/2+(R(3,2)-mu)*e**2,2*P*s1-2*P*U*b,P**2]
T=sum(rho**j*(D[j]+(3-j)*F[j]+fl(F[j])) for j in range(3))
q={'UU':U**2,'Ub':U*b,'bb':b**2,'gU':g*U,'gb':g*b,**f};L=[g,U,b];q9='e m s0 s1 UU Ub bb gU gb'.split()
bas=[([g,rho*(g-U)],P),(L,rho*P),(L,e),(L,rho*e),([q[x] for x in q9],1),([q[x] for x in q9 if x!='e'],rho)];assert len(bas)==len(C['blocks']);S=0
for (v,w),M in zip(bas,C['blocks']):
    psd(M);assert len(M)==len(v);S+=w*sum(R(M[i][j])*v[i]*v[j] for i in range(len(v)) for j in range(len(v)))
for x,y,j,c in C['nonneg']: assert R(c)>=0;S+=R(c)*rho**j*q[x]*q[y]
assert Poly(T-S,*f.values(),rho).is_zero
fc=lambda j,x:co.get('%d|%s'%(j,x),0)
# limits: V(0+)=c(e^2)E^2 (order a), V(inf)=-c1 kappa E + c(P^2) E^2 ; no other monomial has a nonzero limit
assert fc(0,'P s1')==-c1 and mu+fc(1,'e^2')-fc(1,'P^2')>=c2
assert all(k[2:] in('P s1','P e') for k in co if k[0]=='0' and 'P' in k) and not any(k[2:] in('P s0','P m','P s1') for k in co if k[0]=='1')
print('1. Phi >= %s kappa E + %s E^2 with mu = %s: exact identity and positivity verified'%(c1,c2,mu))
# Lemma 2: V1=(5/2)J^2+(2/5)b^2
r,J=symbols('r J');V=R(5,2)*J**2+R(2,5)*b**2;Vd=diff(V,J)*g+diff(V,b)*(J-b)
Q1=expand(5*g**2-2*g*(g-J)-2*J*b-(Vd-V));Q2=expand(3*J**2+4*(J-b)**2-V)
H=lambda Q,v:(hessian(Q,v)/2).tolist()
psd(H(Q1,(g,J,b)))
M2=H(Q2,(J,b));assert M2[0][0]>0 and Matrix(M2).det()>0
print('2. Lemma 2: both matrices positive definite',H(Q1,(g,J,b)),M2)
# final arithmetic, eps = exp(A)-1 bounded above by A+A^2/2+A^3/6*(1+A)
A=R(33,2000);eps=A+A**2/2+A**3/6*(1+A);dl=R(9,4)
k=c1-7*eps-(1+2*eps)*A/2-(1+1/dl)*(1+eps)*A;z=c2-eps/2-4*(R(1,2)+dl)*(1+eps)*A
assert k>0 and z>0;print('3. A0 = 33/2000: coefficient of kappa E >=',N(k,4),', of E^2 >=',N(z,4));assert R(36,100)**2/8<=A
