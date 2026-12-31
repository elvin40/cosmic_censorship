# Independent exact verification of cert_one_field.json and cert_two_fields.json (sympy Poly over QQ; no use of the SDP code).
import json
from sympy import *
rho=symbols('rho');names='U b g P e m s0 s1'.split()
def fld(k):return {n:Symbol(n+k) for n in names}
def dots(F):
    U,b,g,P,e,m,s0,s1=[F[n] for n in names]
    return {U:g-U,b:U-2*b,P:(g-U)**2-P,e:-g**2-e,m:U**2-3*m,s0:g**2-3*s0,s1:g**2-2*s1}
def psd(M):   # strict: all LDL pivots > 0, exact rationals
    A=[[Rational(x) for x in r] for r in M];n=len(A);assert all(A[i][j]==A[j][i] for i in range(n) for j in range(n))
    for i in range(n):
        assert A[i][i]>0
        for j in range(i+1,n):
            f=A[j][i]/A[i][i];A[j]=[x-f*y for x,y in zip(A[j],A[i])]
def tmat(F):  # Gram matrix on L^2(0,1) of (s gamma(s), gamma(s), J(s), U, b, g)
    U,b,g,P,e,m,s0,s1=[F[n] for n in names];h=Rational(1,2)
    return Matrix([[s0,s1,(U**2-m)*h,(U-b)*U,(U-b)*b,(U-b)*g],[s1,P+U**2,U**2*h,U*U,U*b,U*g],[(U**2-m)*h,U**2*h,m,b*U,b*b,b*g],[(U-b)*U,U*U,b*U,U*U,U*b,U*g],[(U-b)*b,U*b,b*b,U*b,b*b,b*g],[(U-b)*g,U*g,b*g,U*g,b*g,g*g]])
quad=lambda F,n:{'UU':F['U']**2,'Ub':F['U']*F['b'],'bb':F['b']**2,'gU':F['g']*F['U'],'gb':F['g']*F['b']}.get(n,F.get(n))
def total(cross,Flist,F0,F1,mu,F2):
    d0=cross('e','e')*(1-mu)-cross('e','UU')+cross('e','m')+cross('m','UU')-cross('UU','UU')/2+cross('P','s0')
    d1=2*cross('P','s1')-2*cross('P','Ub');d2=cross('P','P')
    fl=lambda W:sum(diff(W,x)*y for F in Flist for x,y in dots(F).items())
    return (d0+3*F0+fl(F0))+rho*(d1+2*F1+fl(F1))+rho**2*(d2+F2+fl(F2))
R=Rational
# ---- one field
C=json.load(open('cert_one_field.json'));f=fld('');cr=lambda x,y:quad(f,x)*quad(f,y);co={k:R(v) for k,v in C['F'].items()}
mk=lambda s:prod([Symbol(t.split('^')[0])**int((t.split('^')+['1'])[1]) for t in s.split()])
Fj=[sum(v*mk(k[2:]) for k,v in co.items() if k[0]==str(j)) for j in (0,1)];Fj[0]+=f['P']*f['s0'];Fj[1]+=2*f['P']*f['s1'];mu=R(C['mu'])
T=total(cr,[f],*Fj,mu,f['P']**2)
L=[f['g'],f['U'],f['b']];q9='e m s0 s1 UU Ub bb gU gb'.split()
bas=[([f['g'],rho*(f['g']-f['U'])],f['P']),(L,rho*f['P']),(L,f['e']),(L,rho*f['e']),([quad(f,x) for x in q9],1),([quad(f,x) for x in q9 if x!='e'],rho)]
S=0
assert len(bas)==len(C['blocks'])
for (v,w),M in zip(bas,C['blocks']):psd(M);S+=w*sum(R(M[i][j])*v[i]*v[j] for i in range(len(v)) for j in range(len(v)))
for x,y,j,c in C['nonneg']:assert R(c)>=0;S+=R(c)*rho**j*cr(x,y)
allv=[*f.values(),rho];assert Poly(T-S,*allv).is_zero
fc=lambda j,x:co.get('%d|%s'%(j,x),0)
assert mu<=R(3,2) and mu+fc(1,'e^2')-fc(1,'P^2')>=0 and fc(0,'P s1')==-R(C['kappa']);assert all(k[2:] in('P s1','P e') for k in co if k[0]=='0' and 'P' in k)
print('one field: exact identity and positivity verified, kappa =',C['kappa'],', W4 >= kappa/2 K2^2; mu =',mu)
# ---- two fields
C=json.load(open('cert_two_fields.json'));f,h=fld('f'),fld('h');cr=lambda x,y:quad(f,x)*quad(h,y)+quad(h,x)*quad(f,y);co={k:R(v) for k,v in C['F'].items()}
Fj=[sum(v*cr(*k[2:].split('*')) for k,v in co.items() if k[0]==str(j)) for j in (0,1)];Fj[0]+=cr('P','s0');Fj[1]+=2*cr('P','s1');mu=R(C['mu'])
T=total(cr,[f,h],*Fj,mu,cr('P','P'))
Tf,Th=tmat(f),tmat(h);S=0;I5=[0,2,3,4,5];B=C['blocks'];k=0
sw=lambda p:p+p.subs({**{f[n]:h[n] for n in names},**{h[n]:f[n] for n in names}},simultaneous=True)
v=[h['g'],rho*(h['g']-h['U'])];M=B[0];psd(M);S+=sw(f['P']*sum(R(M[i][j])*v[i]*v[j] for i in (0,1) for j in (0,1)))
for (z,j,I),M in zip([('P',1,[3,4,5])]+[(z,j,I5) for z in('e','s0','s1') for j in (0,1)],B[1:8]):
    psd(M);assert len(M)==len(I);S+=sw(rho**j*f[z]*sum(R(M[a][c])*Th[I[a],I[c]] for a in range(len(I)) for c in range(len(I))))
pr=[(i,j) for i in I5 for j in I5 if (i,j)!=(5,5)]
for j,M in enumerate(B[8:10]):
    psd(M);assert len(M)==24;S+=rho**j*sum(R(M[a][c])*Tf[pr[a][0],pr[c][0]]*Th[pr[a][1],pr[c][1]] for a in range(24) for c in range(24))
assert len(B)==10
for x,y,j,c in C['nonneg']:assert R(c)>=0;S+=R(c)*rho**j*cr(x,y)
allv=[*f.values(),*h.values(),rho];assert Poly(T-S,*allv).is_zero
fc=lambda j,x:co.get('%d|%s'%(j,x),0)
assert mu<R(3,2) and mu+fc(1,'e*e')-fc(1,'P*P')>=0 and fc(0,'P*s1')==-R(C['kappa']);assert all(k[2:] in('P*s1','P*e') for k in co if k[0]=='0' and 'P' in k)
print('two fields: exact identity and positivity verified, kappa =',C['kappa'],', E1 >= kappa K2(f) K2(h); mu =',mu)
