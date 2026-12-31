"""Check of step 2 of Theorem 1 on computed solutions: (A z Phi)_z = lam sin2F/(q(1-z^2)), and of the first integral; and of the Hardy step of the proof (random g)."""
from hom import *
for f,al in (('pts/0_0.03.npz',.03),('pts/0_0.15.npz',.15),('pts/0_0.3.npz',.3)):
    d=np.load(f); G=Grid(int(d['ne']),12); v=d['v']; N=G.N; F,g,A,L=v[:4*N].reshape(4,N); z=np.exp(L); lam=float(d['lam']); q=1+al*(1-z*z)*g*g; m=z<.95
    lhs=((G.D@(A*z*g))/v[-1])[m]; r=(z*lam*np.sin(2*F))[m]/(1-z[m]**2); print(f,'relative error of the equation %.1e'%(np.max(abs(lhs-r))/max(abs(r))),'first integral %.1e'%abs(A*(1-al*(1-z*z)*g*g)-1+2*al*lam*np.sin(F)**2).max())
r=np.random.default_rng(0); s=np.linspace(1e-6,60,200001); ds=s[1]-s[0]; m=9
for _ in range(2000):
    k=sum(r.normal()*np.sin(np.pi*j*s/60) for j in range(1,30))*np.exp(-r.uniform(0,1)*s) if _<200 else None
    if k is None: break
    a=(np.gradient(k,ds)**2+k*k/4).sum(); b=.25*(k*k/(-np.expm1(-2*s))).sum(); m=min(m,a/b)
print('smallest quotient of the inequality in step 4 over 200 random functions: %.4f (must exceed 1)'%m)
