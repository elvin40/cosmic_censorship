"""Kasner (-1,2,2)/3. Cross-focusing weight K:=-L(D^2 trchibar) (affine L, g(L,Lbar)=-2, sections t=const) on (i) the past cone N of O, (ii) outgoing cones of axis points (t=1), future = decreasing t.
Exact on the equator (sympy); all generators numerically. Then the second variation of -log Z, Z=int K e^{-(gam1-gam)}dD."""
import sympy as sp, numpy as np
t,r=sp.symbols('t r',positive=True); R=sp.Rational
def eq(rho0,w,s,name):                                   # s=+1: generator moves to larger t (N, past directed); s=-1: smaller t (future outgoing cone)
    om=t**R(-2,3); D2=t**R(1,3)*w*rho0          # area density per dq dphi at q=0
    H=t**R(4,3)/w+1/(t**R(2,3)*rho0); p=1/(3*t); dl=1/om                    # d lambda=dt/om
    trc=om*(s*p+H); assert sp.simplify(trc-s*om*sp.diff(sp.log(D2),t))==0       # = L log D^2
    D=sp.sqrt(D2); Ldl=lambda f:s*om*sp.diff(f,t); psi=sp.log(t**R(-1,3)*w/(t**R(2,3)*rho0)); assert sp.simplify(Ldl(Ldl(D))/D+Ldl(psi)**2/4)==0     # Raychaudhuri
    mtb=(H-s*p)/om; K=sp.simplify(Ldl(D2*mtb)); print(name,'| D^2(-trchibar)=',sp.simplify(D2*mtb),'| K=',sp.factor(K)); return sp.lambdify(t,K),sp.lambdify(t,mtb)
eq(3*t**R(1,3),R(3,7)*t**R(7,3),1,'N, equator')
K,m=eq(3*(1-t**R(1,3)),R(3,7)*(1-t**R(7,3)),-1,'outgoing cone of (t=1,axis), equator'); T=np.linspace(.999,.001,1000); k=np.array([K(v) for v in T]); print('   equator K: near vertex %.4f, min over t in (0.001,1) %.4f at t=%.3f; -trchibar>0 everywhere: %s'%(k[0],k.min(),T[k.argmin()],all(m(v)>0 for v in T)))
# general q
gx,gw=np.polynomial.legendre.leggauss(60)
def cone(q,ts,N):
    """rho,x and q-derivatives to second order at times ts; N: integrate 0..t (in s^(1/3)), else t..1"""
    out=[]
    for tt in ts:
        a,b=(0,tt**(1/3)) if N else (tt**(1/3),1.); y=a+(b-a)*(1+gx)/2; w=(b-a)/2*gw*3*y*y; s=y**3; u=1+q*q*s*s
        f=lambda g:(w*g).sum(); r0=f(s**(-2/3)*u**-.5); r1=f(-q*s**(4/3)*u**-1.5); r2=f(s**(4/3)*(-u**-1.5+3*q*q*s*s*u**-2.5)); x1=f(s**(4/3)*u**-1.5); x2=f(-3*q*s**(10/3)*u**-2.5); out.append((r0,r1,r2,x1,x2))
    return np.array(out).T
def weights(q,ts,N):
    r0,r1,r2,x1,x2=cone(q,ts,N); s=1. if N else -1.; X1,X2,R0,R1,R2=ts**(-1/3)*x1,ts**(-1/3)*x2,ts**(2/3)*r0,ts**(2/3)*r1,ts**(2/3)*r2; l=np.hypot(X1,R1)
    H=(R1*X2-X1*R2)/l**3+X1/(R0*l); p=(-X1**2/3+2*R1**2/3)/l**2/ts+2/3/ts; om=np.sqrt(q*q*ts**(2/3)+ts**(-4/3)); om1=np.sqrt(1+q*q); D2=l*R0*(1+q*q)**1.5
    return D2,(om/om1)*(s*p+H),(om1/om)*(H-s*p),om/om1,s
def Kfun(q,ts,N,d=1e-4):
    f=lambda z:(lambda a:a[0]*a[2])(weights(q,z,N)); D2,tc,mb,om,s=weights(q,ts,N); K=s*om*(f(ts*(1+d))-f(ts*(1-d)))/(2*d*ts); c=s*om*(np.log(weights(q,ts*(1+d),N)[0])-np.log(weights(q,ts*(1-d),N)[0]))/(2*d*ts); return K,mb,tc,abs(c-tc).max()
print('N (one t suffices by scaling: depends on q t). columns q t, K>0?, -trchibar*t')
z=np.array([1e-3,.1,.3,.5,.7,1.,1.5,2.,4.,10.,50.,300.]); 
for v in z:
    K_,mb,tc,e=Kfun(v,np.array([1.]),True); print('   qt=%7.3f K %+.4f  D^2-weighted  -trchibar %+.4f  trchi %.4f (check %.0e)'%(v,K_[0],mb[0],tc[0],e))
print('outgoing cone of axis point t=1: min of K over 0.002<t<0.995, and where trchi changes sign')
for q in (0,.2,.5,1,2,5,20,100):
    ts=np.linspace(.99,.002,600); K_,mb,tc,e=Kfun(q,ts,False); print('   q=%6.1f K(near vertex) %.3f min K %+.4f at t=%.3f; first K<0 at t=%s; min -trchibar %+.4f; trchi<0 from t=%s'%(q,K_[0],K_.min(),ts[K_.argmin()],('%.3f'%ts[np.argmax(K_<0)]) if (K_<0).any() else 'never',mb.min(),('%.3f'%ts[np.argmax(tc<0)]) if (tc<0).any() else 'never'))
# second variation of -log Z on the equator generator of the outgoing cone with frozen K, X(sigma)+a zeta, polarized
q=0.; ts=np.linspace(.995,.05,4001); D2,tc,mb,om,s=weights(q,ts,False); K_=Kfun(q,ts,False)[0]; r0,r1,r2,x1,x2=cone(q,ts,False); psi=np.log(ts**(-1/3)*x1/(ts**(2/3)*r0)); D=np.sqrt(D2); mono=D[1:]>D[:-1]; n=len(D) if mono.all() else np.argmin(mono); D,psi,K_=D[:n],psi[:n],K_[:n]
ci=lambda f:np.r_[0,np.cumsum((f[1:]+f[:-1])/2*np.diff(np.log(D)))]; tz=lambda f:np.trapezoid(f,D); dp=np.gradient(psi,np.log(D)); ze=D**2*np.cos(3*np.log(D)); dz=np.gradient(ze,np.log(D))
def F(a): g=ci((dp+a*dz)**2/4); return -np.log(tz(K_*np.exp(g-g[-1])))
d=.02; num=(F(d)-2*F(0)+F(-d))/d**2; g=ci(dp**2/4); G=K_*np.exp(g-g[-1]); G/=tz(G); Ga=ci(dp*dz/2); S=ci(dz**2/2); var=tz(G*(Ga-tz(G*Ga))**2); print('second variation of -log Z: difference quotient %.6f, -Var+<delta^2(gam1-gam)> %.6f; Var %.6f'%(num,-var+tz(G*(S[-1]-S)),var))
