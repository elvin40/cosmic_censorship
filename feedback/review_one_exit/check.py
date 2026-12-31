"""Checks for REVIEW_ONE_EXIT.md. Run: ../.venv/bin/python check.py"""
import sympy as sp, numpy as np
r,x,y,s=sp.symbols('r x y sigma',real=True); e,c,q=sp.symbols('epsilon c q',real=True)
X=[r,x,y,s]
def metric(S,ep,B):               # [Cat] (2.1); W=-(S_y dx-S_x dy), dB=-4S dx^dy
    D=r**2+S**2; W=sp.Matrix([0,-sp.diff(S,y),sp.diff(S,x),0]); b=sp.Matrix([0,B[0],B[1],1]); w=W+sp.Matrix([1,0,0,0])
    g=(r+ep*S)/D*b*b.T+(b*w.T+w*b.T)/2; g[1,1]+=D; g[2,2]+=D
    return g
def B_of(S): return (sp.integrate(4*S,(y,0,y)),sp.Integer(0))   # d(B1 dx)= -B1_y dx^dy = -4S
def pull(g,m):
    J=sp.Matrix(4,4,lambda i,j:sp.diff(m[i],X[j])); return J.T*g.subs(dict(zip(X,m)),simultaneous=True)*J
def lie(g,Y): return sp.Matrix(4,4,lambda i,j:sum(Y[k]*sp.diff(g[i,j],X[k])+g[k,j]*sp.diff(Y[k],X[i])+g[i,k]*sp.diff(Y[k],X[j]) for k in range(4)))

# 1. g_eps=F(eps,0) has an isometry that fixes O and P and does not commute with K, so (H3) fails.
S=e*(x**2+y**2); g=metric(S,e,(e*y*(x**2+y**2),-e*x*(x**2+y**2)))
a=-e*sp.log(r)                    # reflection of (sigma,phi) with a logarithmic twist; both signs tried
ok=[]
for sg in (1,-1):
    C,Sn=sp.cos(sg*a),sp.sin(sg*a); m=[r,C*x+Sn*y,Sn*x-C*y,-s-r**2/2]; d=pull(g,m)-g
    ok.append(all(sp.simplify(d[i,j])==0 for i in range(4) for j in range(4)))
print("1. (sigma,phi)->(-sigma-r^2/2, -phi -/+ eps log r) is an isometry of F(eps,0):",ok); assert any(ok)
K=[2*r/3,x/3,y/3,4*s/3]
assert all(sp.simplify(v)==0 for v in lie(g,K)-2*g)
print("   K rotates phi by 2 eps/3 per unit of log s after this map; spin 2: frequency 4 eps/3")

# 2. tangent of F(0,c) at Kasner = (x-odd twist mode) + gauge + rotated exponent change delta p_xy = c/3
g0=metric(sp.Integer(0),0,(0,0)); Sq=x**2-y**2
h=sp.diff(metric(q*Sq,0,B_of(q*Sq)),q).subs(q,0)
hs=lambda M:M.applyfunc(sp.simplify)
hr=hs(pull(h,[r,x,y,-s-r**2/2])); assert hs(pull(g0,[r,x,y,-s-r**2/2])-g0)==sp.zeros(4)
even=hs((h+hr)/2); f=sp.log(r)/2
found=None
for sg in (1,-1):
    for add in (0,):
        rem=hs(even-lie(g0,[0,sg*f*y,sg*f*x,0]))
        if rem[0,1]==0 and rem[0,2]==0: found=(sg,rem)
print("2. x-even part of dF/dc at Kasner, after gauge:",found[1].tolist())
# log r = (2/3) log t up to a constant; g_xy = r^2 * 2 dp_xy log t
dp=sp.simplify(found[1][1,2]/r**2/sp.log(r))*sp.Rational(2,3)/2; print("   delta p_xy / c =",dp); assert abs(dp)==sp.Rational(1,3)

# 3. Kasner rates of the three quadratic twist modes in terms of e=(p3-p2)/2
u=sp.symbols('u',positive=True); D=1+u+u*u; p1,p2,p3=-u/D,(1+u)/D,u*(1+u)/D; E=(p3-p2)/2; dl=sp.symbols('d')
ser=lambda f:sp.series(f.subs(u,1+dl),dl,0,3).removeO()
for nm,rate,lead in (("zz",(2*u-2)/D,2),("yz",(2*u-u*u-1)/D,0),("yy",(2*u-2*u*u)/D,-2)):
    print("3. rate",nm,"-",lead,"e + 3 e^2 =",sp.expand(ser(rate)-lead*ser(E)+3*ser(E**2)).subs(dl**3,0).subs(dl**4,0))
    assert sp.series(ser(rate)-lead*ser(E)+3*ser(E**2),dl,0,3).removeO()==0

# 4. Cubic normal form. Coefficient a fixed by the exact rate (1-k)/3 of F(eps,c).
eps,cc=sp.symbols('eps cc',positive=True); al=sp.symbols('al')
Csol=sp.series(((1-sp.sqrt(((1-4*eps**2)+sp.sqrt((1-4*eps**2)**2+16*(eps**2-cc**2*(1+eps**2))))/2))/3),cc,0,3).removeO()
print("4. (1-k)/3 to order c^2:",sp.simplify(Csol)," at eps->0:",sp.limit(sp.simplify(Csol),eps,0))
print("   (c/3)^2 (3+a/2) = 2c^2/3 gives a =",sp.solve(sp.Rational(1,9)*(3+al/2)-sp.Rational(2,3),al))
# identity: d/dtau log|Z| = 6|C|^2, Z=(C-i d) conj(C+i d)
C1,C2,d1,d2,ep=sp.symbols('C1 C2 d1 d2 ep',real=True)
def rhs(ep,C,d,a=6):
    dot=C[0]*d[0]+C[1]*d[1]; De=d[0]**2+d[1]**2-C[0]**2-C[1]**2
    return 2*dot-3*ep*De,[2*ep*d[i]-3*De*C[i] for i in (0,1)],[-2*ep*C[i]+a*dot*C[i] for i in (0,1)]
_,Cp,dpv=rhs(ep,(C1,C2),(d1,d2))
Ap,Am=(C1+d2)**2+(C2-d1)**2,(C1-d2)**2+(C2+d1)**2    # |C-id|^2, |C+id|^2 with C=C1+iC2
Der=lambda F:sum(sp.diff(F,v)*w for v,w in zip((C1,C2,d1,d2),Cp+dpv))
res=sp.simplify(sp.expand(Der(Ap)*Am+Ap*Der(Am)-12*(C1**2+C2**2)*Ap*Am)); print("   (|Z|^2)' - 12|C|^2|Z|^2 =",res); assert res==0

# 5. Random orbits of the cubic system: exit of the ball 3R0, or not, by time Tmax.
rng=np.random.default_rng(0)
def orbit(v,R=.3,Tmax=4e4):
    t=0.
    F=lambda v:np.array((lambda o:[o[0],*o[1],*o[2]])(rhs(v[0],v[1:3],v[3:5])))
    while t<Tmax:
        n=np.linalg.norm(v)
        if n>R: return t
        h=.1/n; k1=F(v);k2=F(v+h/2*k1);k3=F(v+h/2*k2);k4=F(v+h*k3); v=v+h/6*(k1+2*k2+2*k3+k4); t+=h
    return None
T=[orbit(.1*(lambda w:w/np.linalg.norm(w))(rng.normal(size=5))) for _ in range(60)]
print("5. generic starts of size 0.1 that leave the ball 0.3: %d of 60, median time %.0f"%(sum(t is not None for t in T),np.median([t for t in T if t is not None])))
C=np.array([.05,.02]); print("   start on F+ (d=JC):",orbit(np.array([.08,*C,-C[1],C[0]]),Tmax=3e3)," (None = stays)")

# 6. Gowdy: growing twist modes e^{P}Q ~ theta^k have rate (4/(v^2+3))(v-k), k>=1. N(v) against m=1.
for v in (.5,1.5,2.5,3.5): print("6. v=%.1f N=%d m=1"%(v,sum(v-k>0 for k in range(1,9))))

# 7. [Fam] 4.3 mode (r-u_-)^q for ALL eps, k (there: three exact pairs). c enters modulo its defining relation (2.2).
v,k=sp.symbols('v k',real=True); br=-k
den=br**2+4*e**2; b,dq=c*(e*br+2*e)/den, c*(2*e**2-br)/den        # real, imaginary part of c(e-i)/(br-2ie)
zz=sp.expand(c*(e-sp.I)*(br+2*sp.I*e)); assert sp.expand(sp.re(zz)-c*(e*br+2*e))==0 and sp.expand(sp.im(zz)-c*(2*e**2-br))==0
Tt=v-2*c*x*y-((1+br)/2*(x**2+y**2)+b*(x**2-y**2)+2*(dq-c)*x*y); hh=c*(e*(x**2-y**2)-2*x*y)
for ws in (1,-1):
    w=2+ws*2*sp.I*e; q0=-w-(1+br)/2; R=-y*sp.diff(Tt,x)+x*sp.diff(Tt,y)
    P=-4*(w+1)*q0*Tt-4*v*q0*(q0-1)-4*e*q0*(q0-1)*R-4*hh*q0*(q0-1)+q0*(q0-1)*(sp.diff(Tt,x)**2+sp.diff(Tt,y)**2)+q0*Tt*(sp.diff(Tt,x,2)+sp.diff(Tt,y,2))
    num=sp.expand(sp.numer(sp.together(P))); num=sp.expand(num.subs(c**2,(1-k**2)*den/(4*(1+e**2))))
    print("7. residual for all (eps,k), sign",ws,":",sp.simplify(num))
