import sympy as sp, mpmath as mp, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
mp.mp.dps=40
print("== 1. flat exterior, homogeneous degree nu: smooth at N => exponent 1+nu at H; b from F(0)F'(0)")
# (1-y^2)F''+2 nu y F' - V F=0, y=t/r, V even; series of the smooth solution at z=1 (z=-y), x=z-1
def series(nu,N,wm,l=0,n=260):
    nu=mp.mpf(nu)
    # x-polynomials; multiply by Q=(z^2+1)^2 for the wave-map potential 2cos2f0=2(2(z^2-1)^2/(z^2+1)^2-1)
    def pm(a,b):
        r=[mp.mpf(0)]*(len(a)+len(b)-1)
        for i,u in enumerate(a):
            for j,v in enumerate(b): r[i+j]+=u*v
        return r
    z2p=[2,2,1]; z2m=[0,2,1]            # z^2+1, z^2-1
    Q=pm(z2p,z2p) if wm else [mp.mpf(1)]
    A=[-c for c in pm(z2m,Q)]           # (1-z^2)Q
    B=[2*nu*c for c in pm([1,1],Q)]
    if wm:
        M=pm(z2m,z2m); C=[-(nu*(nu+1)*q-2*(2*m-q)) for q,m in zip(Q,M)]
    else: C=[-(nu*(nu+1)-l*(l+1))]
    c=[mp.mpf(1)]
    for k in range(n):                  # coefficient of x^k determines c[k+1]
        s=mp.mpf(0)
        for i,a in enumerate(A):
            m=k+2-i
            if i>=2 and 0<=m<len(c): s+=a*m*(m-1)*c[m]
        for i,b in enumerate(B):
            m=k+1-i
            if i>=1 and 0<=m<len(c): s+=b*m*c[m]
        for i,d in enumerate(C):
            m=k-i
            if 0<=m<len(c): s+=d*c[m]
        c.append(-s/((k+1)*(A[1]*k+B[0])))
    return c
ev=lambda c,x:(sum(a*x**i for i,a in enumerate(c)),sum(i*a*x**(i-1) for i,a in enumerate(c) if i))
def b(nu,wm,l=0):
    c=series(nu,0,wm,l,400 if wm else 1200)
    F,dF=ev(c,mp.mpf(-1)); dF=-dF       # derivative in y at y=0
    return -2**(1+mp.mpf(nu))*F*dF/(1+nu)
# flat l=0 : F ∝ (1-y)^{1+nu}: b should be 2^{-(1+nu)}
for nu in (0.3,0.67,1.4): print("  flat l=0 nu",nu,"b",mp.nstr(b(nu,False),10),"exact",mp.nstr(mp.mpf(2)**(-(1+mp.mpf(nu))),10))
for l in (1,2): print("  flat l=%d"%l,[(nu,mp.nstr(b(nu,False,l),6)) for nu in (0.05,0.3,0.67,0.999999,1.5)])
print("== 2. wave map f0=2 arctan(r/-t): decaying mode and its singular coefficient at H")
def mis(nu):
    V=lambda z: nu*(nu+1)-2*(2*((z*z-1)/(z*z+1))**2-1)
    c2=0
    Z=2000.
    s=solve_ivp(lambda z,u:[u[1],(V(z)*u[0]-2*nu*z*u[1])/(1-z*z)],[Z,1.5],[Z**(nu-1),(nu-1)*Z**(nu-2)],method='DOP853',rtol=1e-12,atol=1e-30)
    F,dF=[float(x) for x in ev(series(nu,0,True),mp.mpf('0.5'))]
    u=s.y[:,-1]; return (u[0]*dF-u[1]*F)/np.hypot(*u)/np.hypot(F,dF)
nu=brentq(mis,0.5,0.6,xtol=1e-11); print("  mode rate -nu, nu =",nu,"(published 0.5425)"); print("  shift mode nu=-0.99999 mismatch (should be ~0):",mis(-0.99999))
bb=b(nu,True); print("  normalised F(N)=1: b =",mp.nstr(bb,8)," => field is C^{1,%.3f} at H, second derivative |w|^%.3f"%(nu,nu-1))
print("  zeros of b(nu) on (0.02,0.98) grid sign:",[int(mp.sign(b(x,True))) for x in np.linspace(.02,.98,13)])
print("== 3. exponent law (1+nu)/(1-a) on self-similar Vaidya, m=mu v")
x,mu,n,l=sp.symbols('x mu nu l'); F=sp.Function('F'); v,r=sp.symbols('v r',positive=True)
f=1-2*mu*v/r; ph=r**n*F(v/r)
op=sp.diff(r**2*(f*sp.diff(ph,r)+sp.diff(ph,v)),r)/r**2+sp.diff(r**2*sp.diff(ph,r),v)/r**2-l*(l+1)*ph/r**2
op=sp.simplify((op.subs(v,x*r).doit()*r**(2-n)))
op=sp.expand(op); G=sp.Function('G')
# numeric coefficients of F'',F'
def coef(mu0,nu0):
    t=sp.Symbol('t'); e=sp.expand(sp.simplify(sum([0])+op.subs({mu:mu0,n:nu0,l:2})))
    e=e.doit(); A=sp.simplify(e.coeff(sp.Derivative(F(x),(x,2)))); B=sp.simplify(e.coeff(sp.Derivative(F(x),x)))
    X=min(sp.nroots(2*mu0*x**2-x+2)); return A,B,X
# hand-reduced form (independent): L phi with F: coefficients from chain rule
for mu0,nu0 in ((sp.Rational(1,20),sp.Rational(1,3)),(sp.Rational(1,18),sp.Rational(7,10))):
    X=sp.nsimplify(min(sp.solve(2*mu0*x**2-x+2,x),key=lambda q:float(q)))
    A=-2*x+x**2*(1-2*mu0*x)
    # B by applying operator to trial F=x and F=1
    def L(FF):
        p=r**nu0*FF(v/r); ff=1-2*mu0*v/r
        o=sp.diff(r**2*(ff*sp.diff(p,r)+sp.diff(p,v)),r)/r**2+sp.diff(r**2*sp.diff(p,r),v)/r**2
        return sp.simplify((o*r**(2-nu0)).subs(v,x*r))
    L0=L(lambda q:sp.Integer(1)); L1=L(lambda q:q); L2=L(lambda q:q**2)
    B=sp.simplify(L1-x*L0); A2=sp.simplify((L2-x**2*L0-2*x*B)/2)
    s=1-(B/sp.diff(A2,x)).subs(x,X); a=mu0*X**2
    print("  mu",mu0,"nu",nu0,"Frobenius",sp.N(s,12),"law",sp.N((1+nu0)/(1-a),12),"a+",sp.N(a,6))
print("== 4. candidate canonical perturbation h=Rm(K,.,K,.) on Kasner: linearised Ricci")
X=sp.symbols('t x y z',positive=True); t=X[0]; e=sp.Symbol('e')
def ricci(g,order1=True):
    gi=g.inv(); 
    return gi
def ric_lin(g,h):
    gi=g.inv(); R4=range(4)
    Ga=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in R4)/2 for c in R4] for b in R4] for a in R4]
    def cov(T,rank):  # covariant derivative of a lower-index tensor given as dict function
        import itertools
        out={}
        for idx in itertools.product(R4,repeat=rank):
            for c in R4:
                s=sp.diff(T[idx],X[c])
                for p in range(rank):
                    for d in R4:
                        if Ga[d][c][idx[p]]!=0:
                            j=list(idx); j[p]=d; s-=Ga[d][c][idx[p]]*T[tuple(j)]
                out[idx+(c,)]=sp.expand(s)
        return out
    H={(a,b):h[a,b] for a in R4 for b in R4}
    D2=cov(cov(H,2),3) # h_{ab;cd}
    tr=sum(gi[a,a]*h[a,a] for a in R4); T1=cov({(): tr},0); T2=cov(T1,1)
    M=sp.zeros(4,4)
    for a in R4:
        for b in R4:
            M[a,b]=sp.simplify(sum(gi[c,c]*(D2[(c,a,b,c)]+D2[(c,b,a,c)]-D2[(a,b,c,c)]) for c in R4)/2-T2[(a,b)]/2)
    return M,Ga
p=[sp.Rational(-1,3),sp.Rational(2,3),sp.Rational(2,3)]
g=sp.diag(-1,*[t**(2*q) for q in p]); K=[t]+[(1-p[i])*X[i+1] for i in range(3)]
Rm={}
for i in range(3): Rm[(0,i+1)]=p[i]*(1-p[i])*t**(2*p[i]-2)     # R_{titi} (sign conv)
for i in range(3):
    for j in range(3):
        if i!=j: Rm[(i+1,j+1)]=p[i]*p[j]*t**(2*p[i]+2*p[j]-2)
h=sp.zeros(4,4)
for (a,b_),val in Rm.items():
    for (P,Q_) in ({(a,b_),(b_,a)} if a==0 else {(a,b_)}):
        h[P,P]+=val*K[Q_]**2; h[P,Q_]-=val*K[P]*K[Q_]
h=h.applyfunc(sp.expand)
print("  tracefree check:",sp.simplify(sum(g.inv()[a,a]*h[a,a] for a in range(4))))
M,_=ric_lin(g,h); print("  Ric'[h] (tt, xx, yy):",[sp.factor(M[i,i]) for i in (0,1,2)])
M0,_=ric_lin(g,g); print("  control h=g gives zero:",M0==sp.zeros(4,4))
hh=sp.zeros(4,4)
for i in range(3): hh[i+1,i+1]=t**(2*p[i])*X[i+1]
print("== 5. blueshift 1-m on Kasner cones along S = k log R (almost every generator)")
for k in (0,.25,.5,.75,1,1.5,2,3,5,20):
    q=[(1+k)/2,(1-k)/2,(k*k-1)/4]; c=1+q[2]; P=sorted(u/c for u in q); print("  k",k,"p",[round(float(u),3) for u in P],"1-m",round(float((1-P[2])/(2*(1+P[2]))),4))
print("== 6. Roberts exterior: mass on the future cone u=0")
u,w,pp=sp.symbols('u v p',positive=True); R=sp.sqrt((1-pp**2)*w**2-2*u*w+u**2)/2
mR=sp.simplify((R/2*(1+4*sp.diff(R,u)*sp.diff(R,w)))); print("  m(u=0) =",sp.simplify(mR.subs(u,0)),"  m*r =",sp.simplify(mR*R))
print("== 7. flat identity on Re nu=-1: b nonzero; conserved W")
for tau in (0.5,2.0): print("  tau",tau,"|b| exact l=0:",abs(mp.mpf(2)**(-1j*tau)))
y,ta,Vr,a0,a1,b0,b1=sp.symbols('y tau V a0 a1 b0 b1',real=True); F0=a0+sp.I*b0; F1=a1+sp.I*b1; n1=-1+sp.I*ta
P2=-2*n1*y*F1+(n1*(n1+1)+Vr)*F0      # (1-y^2)F''
dW=sp.im(sp.expand(sp.conjugate(F0)*(P2-2*y*F1)))+ta*(a0**2+b0**2)+2*ta*y*(a0*a1+b0*b1)
assert sp.expand(dW)==0; print("  d/dy[(1-y^2)Im(conj(F)F')+tau y|F|^2]=0 : verified, any real V")
