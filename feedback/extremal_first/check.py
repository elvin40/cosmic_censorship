"""Checks for EXTREMAL_FIRST.md. Run: ../.venv/bin/python check.py  (units M=1 where stated)"""
import numpy as np, sympy as sp
r,th,ph,v,e,x,p=sp.symbols('r theta phi v epsilon x p',real=True)
M=sp.Integer(1); a=sp.Integer(1); s2=sp.sin(th)**2
R2=r**2+a**2*sp.cos(th)**2; D=r**2-2*M*r+a**2
# ingoing Kerr metric, coordinates (v,r,th,ph)
g=sp.zeros(4); g[0,0]=-(1-2*M*r/R2); g[0,1]=g[1,0]=1; g[0,3]=g[3,0]=-2*M*r*a*s2/R2
g[1,3]=g[3,1]=-a*s2; g[2,2]=R2; g[3,3]=((r**2+a**2)**2-D*a**2*s2)*s2/R2
gi=sp.simplify(g.inv())
# 1 slices v=f(r)+const: norm of d(v-f), p=f'
n=sp.simplify(R2*(gi[0,0]-2*p*gi[0,1]+p**2*gi[1,1])-(a**2*s2-2*p*(r**2+a**2)+p**2*D)); assert n==0
q=lambda pp:sp.simplify(a**2-2*pp*(r**2+a**2)+pp**2*D)
print("1 ok slice norm (sup over theta): p=(2r^2+a^2)/Delta ->",sp.factor(q((2*r**2+a**2)/D)))
# 2 expansion of the spheres v,r=const, normal l=K+...,  K=d_v+Omega d_phi, Omega=1/2
sq=sp.sqrt(R2*g[3,3]); c1=sp.integrate(sp.simplify(sp.diff(R2*g[3,3],r)/(2*sp.sin(th)*sp.sqrt(sp.simplify(R2*g[3,3]/s2)))).subs(r,1),(th,0,sp.pi))*2*sp.pi
print("2 dA/dr at r=M:",sp.simplify(c1),"(8 pi M)")
def theta_out(rf):
    """K-normalized outgoing expansion of the axisymmetric surface r=rf(theta), v=T; exact"""
    rp=sp.diff(rf,th); G=g.subs(r,rf)
    e1=sp.Matrix([0,rp,1,0]); e2=sp.Matrix([0,0,0,1])
    # null normals l: components l=(1,A,B,C) solving l.e1=l.e2=0, l.l=0, root continuous to K
    A,B,C=sp.symbols('A B C')
    return G,e1,e2
# numeric linearization: expansion of r=1+eps*u(theta), via variation of area element along l
def th_num(u,du,ddu,eps,t,h=1e-5):
    # surface family; l extended off the surface by flowing points along straight lines l (first variation of area is tensorial for normal l)
    gf=G_num
    def surf(tt): return 1+eps*u(tt), eps*du(tt)
    def lvec(tt):
        rr,rp=surf(tt); G=gf(rr,tt)
        E1=np.array([0,rp,1,0.]); E2=np.array([0,0,0,1.])
        # solve for l=(1,A,B,C): linear in B,C given A, then quadratic for A
        def BC(A):
            m=np.array([[E1@G[:,2],E1@G[:,3]],[E2@G[:,2],E2@G[:,3]]]); b=-np.array([E1@G@np.array([1,A,0,0]),E2@G@np.array([1,A,0,0])])
            return np.linalg.solve(m,b)
        f=lambda A:(lambda w:w@G@w)(np.array([1,A,*BC(A)]))
        A=0.
        for _ in range(60):
            dA=1e-6; A-=f(A)*2*dA/(f(A+dA)-f(A-dA))
        return np.array([1,A,*BC(A)])
    def area2(s):
        def X(tt):
            rr,_=surf(tt); l=lvec(tt); return np.array([0,rr,tt,0.])+s*l
        k=1e-3; dX=(-X(t+2*k)+8*X(t+k)-8*X(t-k)+X(t-2*k))/(12*k); P=X(t); G=gf(P[1],P[2])
        return (dX@G@dX)*G[3,3]-(dX@G[:,3])**2
    return (area2(h)-area2(-h))/(2*h)/(2*area2(0))
def G_num(R,T):
    s=np.sin(T)**2; S=R*R+np.cos(T)**2; d=(R-1)**2
    return np.array([[-(1-2*R/S),1,0,-2*R*s/S],[1,0,0,-s],[0,0,S,0],[-2*R*s/S,-s,0,((R*R+1)**2-d*s)*s/S]])
for X in (.1,.03,.01):
    vals=[th_num(lambda t:1.,lambda t:0.,None,X,t) for t in (.4,1.,1.5)]
    print("2b theta_K/(x^2/(4M^3)) at r=1+%g:"%X,np.round(np.array(vals)/(X*X/4),3))
# 3 adjoint kernel: int (Lg) dA = 0 for the linearization at the extremal horizon (dA=2 sin th)
tt,w=np.polynomial.legendre.leggauss(24); T=np.arccos(tt)
for name,u,du in (("cos",np.cos,lambda t:-np.sin(t)),("cos^2",lambda t:np.cos(t)**2,lambda t:-np.sin(2*t)),("cos^3",lambda t:np.cos(t)**3,lambda t:-3*np.cos(t)**2*np.sin(t))):
    ep=1e-3; L=np.array([(th_num(u,du,None,ep,t)-th_num(u,du,None,-ep,t))/(2*ep) for t in T])
    print("3 g=%s: int Lg dA/int|Lg| dA = %.2e"%(name,(w*L).sum()/(w*abs(L)).sum()))
# 4 thermodynamics near |a|=M: E=dM-Omega dJ
rng=np.random.default_rng(0)
for eps in (1e-2,1e-3,1e-4):
    al,be=rng.uniform(0,1),rng.uniform(-1,1); al+=max(0,be); m=1+al*eps**2/2+0; J=1+be*eps**2
    m=1+al*eps**2; E=(m-1)-.5*(J-1); A=8*np.pi*(m*m+np.sqrt(m**4-J*J)); print("4 eps=%g (A-8pi m^2)/(16 pi sqrt E)=%.5f, r_+ - m over 2 sqrt E=%.5f"%(eps,(A-8*np.pi*m*m)/(16*np.pi*np.sqrt(E)),np.sqrt(m*m-(J/m)**2)/(2*np.sqrt(E))))
# first law at kappa=0: dM=Omega dJ along the extremal family
m=sp.symbols('m',positive=True); assert sp.diff(m)-sp.Rational(1,2)/m*sp.diff(m**2,m)==0; print("4b ok dM=Omega dJ on J=M^2")
# 5 extremal RN with remaining neutral dust mu(v) and a pulse of mass b=eps^2 (Q=1): certificate at time v
for eps in (1e-2,1e-3):
    b=eps**2; Mf=1+b
    for ratio in (0,.1,.5,.9,.999,1.1):
        mu=ratio*b; mm=1+b-mu; ok=mm>=1; Ar=(mm+np.sqrt(mm*mm-1))**2 if ok else 0
        print("5 eps=%g mu/eps^2=%.3f trapped spheres:%s  r_+^2>M_f^2:%s"%(eps,ratio,ok and mm>1,Ar>Mf*Mf))
# 6 late pulse: data amplitude A=delta*lam^k/R^(1+k); E_in=A^2R^2/lam; E_H=E_in*lam*lam^-5 (l=2,m!=0); lam=R^s, 0<=s<=1
for k in range(1,8):
    f=lambda s:s*(2*k-5)-2*k
    print("6 k=%d best s=%d, horizon excess ~ R^%g"%(k,max((0,1),key=f),max(f(0),f(1))))
# 7 Starobinsky product, extremal limit: Gamma ~ [w d]^(2l+1) W prod(k^2+W^2), W=(w-m Om)/(2 pi T)~2(w-mOm)(r+^2+a^2)/d
for mm_ in (0,2):
    out=[]
    for w in (1e-2,1e-3):
        d=1e-9; W=2*(w-mm_*.5)*2/d; out.append(abs((w*d)**5*W*(1+W*W)*(4+W*W)))
    print("7 l=2 m=%d exponent of omega in absorption:"%mm_,round(np.log10(out[0]/out[1]),2))
