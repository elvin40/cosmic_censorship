"""Type N states: Z+ = 1-s/sigma-1/sigma^2, conj(Z-) = 1+s sigma-sigma^2, s=sqrt(w). Flow of (sigma,s) along D+-=d_tau+-Y, commutator check, center flow."""
import sympy as sp, numpy as np
s=sp.symbols('s',real=True); S,Sb=sp.symbols('S Sb')
Zp=1-s/S-1/S**2; Zmb=1+s*S-S**2; Zpb=1-s/Sb-1/Sb**2; Zm=1+s*Sb-Sb**2; w=s**2
print('type N condition (Z+ Zmb-Z+-Zmb)^2+w Z+ Zmb =',sp.simplify((Zp*Zmb-Zp-Zmb)**2+w*Zp*Zmb))
dps=s*(1-Zm*Zmb/4+w/4); dms=s*(1-Zp*Zpb/4+w/4)
ImZm=(Zm-Zmb)/(2*sp.I); ImZp=(Zp-Zpb)/(2*sp.I)
DpZp=w/2*Zp-(Zp-Zm)/2+sp.I*ImZm*(Zp-1); DmZmb=w/2*Zmb-(Zmb-Zpb)/2-sp.I*ImZp*(Zmb-1)
DpS=sp.factor(sp.simplify((DpZp-sp.diff(Zp,s)*dps)/sp.diff(Zp,S))); DmS=sp.factor(sp.simplify((DmZmb-sp.diff(Zmb,s)*dms)/sp.diff(Zmb,S)))
u,v=sp.symbols('u v',real=True); sb={S:u+sp.I*v,Sb:u-sp.I*v}
f=lambda e:sp.simplify(sp.expand(sp.simplify(e.subs(sb))))
P=f(DpS/S); M=f(DmS/S); r=u**2+v**2; q=(u-s)**2+v**2
print('D+ ln sigma:',sp.simplify(sp.re(sp.expand(P))+(r+1)*(q-1)/4)==0, sp.factor(sp.im(sp.expand(P))))
DP=[sp.expand(sp.re(sp.expand(f(DpS)))),sp.expand(sp.im(sp.expand(f(DpS)))),sp.expand(f(dps))]
mS=sp.expand((DmS*4*S*Sb**2).expand().subs(sb)*(Sb*S**2/1).subs(sb).expand())  # multiply by conj(S Sb^2)=Sb S^2 ; |S Sb^2|^2=r^3
DM=[sp.factor(sp.re(mS)/(4*r**3)),sp.factor(sp.im(mS)/(4*r**3)),sp.factor(f(dms))]
X=[u,v,s]; br=lambda A,B:[sum(A[j]*sp.diff(B[i],X[j])-B[j]*sp.diff(A[i],X[j]) for j in range(3)) for i in range(3)]
# [d_tau,Y]=(-1+w/2)Y  =>  [D+,D-]=-2[d_tau,Y]=-(−1+w/2)(D+-D-)
C=br(DP,DM); print('integrability (commutator) =',[sp.simplify(C[i]+(-1+s**2/2)*(DP[i]-DM[i])) for i in range(3)])
U=[sp.factor((DP[i]+DM[i])/2) for i in range(3)]; V=[sp.factor((DP[i]-DM[i])/2) for i in range(3)]
c0={u:0,v:1}; print('center flow on sigma=i:',[sp.simplify(e.subs(c0)) for e in U]); print('Y on sigma=i:',[sp.simplify(e.subs(c0)) for e in V])
J=sp.Matrix(U).jacobian(X).subs(c0).applyfunc(sp.simplify); print('linearization of d_tau at sigma=i:',J,'eigenvalues',J.eigenvals())
inv=sp.factor(sp.Matrix([DP,DM]).row_join(sp.zeros(2,0)).rank()); print('generic rank of (D+,D-):',inv)
mn=sp.Matrix([DP,DM]); cr=[sp.factor(mn[0,i]*mn[1,j]-mn[0,j]*mn[1,i]) for i,j in((1,2),(2,0),(0,1))]; print('D+ x D- =',cr)
fU=sp.lambdify(X,U,'numpy'); 
if __name__=='__main__':
    rng=np.random.default_rng(0); res=[]
    def go(x,sg,T=60.,h=.002):
        t=0
        while t<T:
            k=lambda y:sg*np.array(fU(*y)); k1=k(x); hh=min(h,.02/(1e-9+np.abs(k1).max()/ (1+np.abs(x).max()))); hh=min(hh,.02)
            k2=k(x+hh/2*k1);k3=k(x+hh/2*k2);k4=k(x+hh*k3); x=x+hh/6*(k1+2*k2+2*k3+k4); t+=hh
            if not np.isfinite(x).all() or np.abs(x).max()>1e3 or x[0]**2+x[1]**2<1e-6 or hh<1e-7: return t,x
        return t,x
    for i in range(40):
        x=np.r_[rng.normal(size=2),abs(rng.normal())]; a=go(x,1); b=go(x,-1); res.append((a[0],b[0]))
        if i<25: print(np.round(x,3),'forward: time',round(a[0],2),np.round(a[1],4),' backward: time',round(b[0],2),np.round(b[1],4))
    res=np.array(res); print('both directions bounded for time 60:',int(((res[:,0]>=60)&(res[:,1]>=60)).sum()),'of',len(res),'; forward',int((res[:,0]>=60).sum()),'; backward',int((res[:,1]>=60).sum()))
