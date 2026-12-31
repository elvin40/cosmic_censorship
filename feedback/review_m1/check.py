"""Small checks for REVIEW_M1.md."""
import numpy as np, sympy as sp
# 1. Radial particle in flat space, u=(t-r)/2: e*Delta u / (m*tau) and the claimed lower bound 1/2.
print("1. e*du/(m*dtau), u=(t-r)/2")
for g in (1.,1.5,3.,10.,100.):
    b=(1-1/g**2)**.5; print("  gamma",g,"radial out:",round(g*g*(1-b)/2,5))
print("  => infimum 1/4 (not 1/2): m tau <= 4 e du; equality in the limit for one radial particle that crosses the strip")
# 2. angular extent: radially expanding piece of a null shell, half-angle a: rest mass/energy, integral of T(L,dt)
for a in (.5,.1,.01):
    P=(1+np.cos(a))/2; print("2. null shell cap half-angle",a,"m/E=",round((1-P*P)**.5,5),"m/(E a)=",round((1-P*P)**.5/a,4),"; T(L,d_t)=0 exactly")
# 3. trace-free 2x2 identity and the X equation (TRANSPORT 3.1)
a,b,c,d=sp.symbols('a b c d'); A=sp.Matrix([[a,b],[b,-a]]); B=sp.Matrix([[c,d],[d,-c]])
assert sp.simplify(A*B+B*A-(A*B).trace()*sp.eye(2))==sp.zeros(2); print("3. A.B+B.A = tr(AB) id : ok, so -1/2 trchi + trchi = +1/2 trchi")
# 4. scaled reference: paraboloid section of a flat light cone, generators with dr/ds=f
s,K,f=sp.symbols('s K f',positive=True)
print("4. tr chi for r=K+f s:",sp.simplify(2*f/(K+f*s)),"; f=1:",2/(s+K),"; scaled original normals f=K:",sp.simplify(2*K/(K+K*s)),
      "; difference *s^2 ->",sp.limit((2*f/(K+f*s)-2/(1+s))*s**2,s,sp.oo))
# 5. rescaling g'=g/M of cell components under v=M v', X=sqrt(M) X', U=U'
M=sp.symbols('M',positive=True); J={'U':1,'X':sp.sqrt(M),'V':M}
print("5.",{p:sp.simplify(J[p[0]]*J[p[1]]/M) for p in('UU','UX','UV','XX','VX','VV')})
# 6. gauge step: linearised harmonic condition, plane wave check of (3.3)
U,V,X,Y=x=sp.symbols('U V X Y'); m=sp.Matrix([[0,-2,0,0],[-2,0,0,0],[0,0,1,0],[0,0,0,1]]); mi=m.inv()
xi=[sp.Function('f%d'%i)(*x) for i in range(4)]
h=sp.Matrix(4,4,lambda i,j: sp.diff(xi[i],x[j])+sp.diff(xi[j],x[i]))   # pure gauge
tr=sum(mi[i,j]*h[i,j] for i in range(4) for j in range(4))
G=[sp.expand(sum(mi[e,k]*sp.diff(h[k,j],x[e]) for e in range(4) for k in range(4))-sp.diff(tr,x[j])/2) for j in range(4)]
t2=h[2,2]+h[3,3]
c1=sp.expand(sp.diff(h[1,2],U)-(2*(sp.diff(h[2,2],X)+sp.diff(h[2,3],Y))+sp.diff(h[0,1],X)-sp.diff(h[0,2],V)-sp.diff(t2,X)))
c2=sp.expand(sp.diff(h[1,1],U)-(2*(sp.diff(h[1,2],X)+sp.diff(h[1,3],Y))-sp.diff(t2,V)))
print("6. (3.3) equals -2*gauge condition:",sp.simplify(c1+2*G[2])==0,sp.simplify(c2+2*G[1])==0)
# 7. null-dust beam: integrate x''=-V x in 0<u<d, straight after; focal length vs d+W^2/(8E)
for E,W,d_ in((.01,1,1),(.1,.5,2),(.001,.05,1)):
    k=(8*E/(W*W*d_))**.5; q=k*d_; l=(np.pi/2/k if q>=np.pi/2 else d_+1/np.tan(q)/k); print("7. beam",E,W,d_,"focus",round(l,4),"bound",round(d_+W*W/8/E,4)); assert l<=d_+W*W/8/E+1e-12
# 8. Hoelder step of Theorem 2 for random D with int D^2=4pi
r=np.random.default_rng(0)
for _ in range(1000):
    n=50; w=r.random(n); w*=4*np.pi/w.sum(); D=np.exp(3*r.normal(size=n)); D*=(4*np.pi/(w*D*D).sum())**.5; A=r.random(n)<.5
    if A.any(): assert (w/D)[A].sum()>=w[A].sum()**1.5*(4*np.pi)**-.5*(1-1e-12)
print("8. Hoelder step ok")
