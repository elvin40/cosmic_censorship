"""Setting B: null generator, tau=-log s (s affine, 0 at vertex). y=s r'/r, S=s*shear (2 comps), q=(S1^2+S2^2)/2 [|sigma|^2=S^2/s^2], A=s^2*alpha (free).
y'=y^2-y+q, S'=(2y-1)S+A, B=log r', R=log(r/s): B'=q/y, R'=1-y."""
import numpy as np,sympy as sp,itertools
from scipy.optimize import linprog
from scipy.integrate import solve_ivp,quad
# 1. symbolic: derive the system from r''=-(sig^2/2) r and sig'=-theta sig-alpha
s=sp.symbols('s',positive=True); r=sp.Function('r')(s); g=sp.Function('g')(s); al=sp.Function('al')(s)
sub=lambda e:sp.simplify(e.subs(sp.diff(r,s,2),-g**2*r/2).subs(sp.diff(g,s),-2*sp.diff(r,s)/r*g-al))
y=s*sp.diff(r,s)/r; S=s*g; q=S**2/2; T=lambda f:sub(-s*sp.diff(f,s))
print('residuals:',sp.simplify(T(y)-(y**2-y+q)),sp.simplify(T(S)-((2*y-1)*S+s**2*al)),sp.simplify(T(sp.log(sp.diff(r,s)))-q/y),sp.simplify(T(sp.log(r/s))-(1-y)))
# 2. LP over all polynomials L(y,S1,S2) of degree<=4, |coef|<=1: maximize the mean of L' subject to L'>=0 at all sample points and all |A|<=A0
M=[e for e in itertools.product(range(5),repeat=3) if 0<sum(e)<=4]; Y,s1,s2=[z.ravel() for z in np.meshgrid(np.linspace(0,1,9),np.linspace(-1,1,9),np.linspace(-1,1,9),indexing='ij')]
mon=lambda e,d=None:(lambda p:np.prod([(z**k) for z,k in zip((Y,s1,s2),p)],0))(e) if d is None else (e[d]*np.prod([z**max(k-(i==d),0) for i,(z,k) in enumerate(zip((Y,s1,s2),e))],0))
G=[np.array([mon(e,d)*np.ones(len(Y)) for e in M]).T for d in range(3)]
Y0,U0,V0=Y,s1,s2; rg=np.random.default_rng(0)
for A0 in (0,.05,.1,.2,.36,.6,1,3):
    yn=np.r_[rg.uniform(0,1,1500),1-rg.uniform(0,1,2500)**2*min(A0**2,1)]; rn=np.r_[rg.uniform(0,1,1500)*min(3*A0,1),np.sqrt(2*yn[1500:]*(1-yn[1500:]))*rg.uniform(.5,1.5,2500)]; pn=rg.uniform(0,2*np.pi,4000)
    Y,s1,s2=np.r_[Y0,yn],np.r_[U0,rn*np.cos(pn)],np.r_[V0,rn*np.sin(pn)]; G=[np.array([mon(e,d)*np.ones(len(Y)) for e in M]).T for d in range(3)]   # extra points near the equilibria q=y(1-y), y near 1
    rows=[]
    for ph in (np.arange(12)*np.pi/6 if A0 else [0]): rows.append(G[0]*(Y*Y-Y+(s1**2+s2**2)/2)[:,None]+G[1]*((2*Y-1)*s1+A0*np.cos(ph))[:,None]+G[2]*((2*Y-1)*s2+A0*np.sin(ph))[:,None])
    D=np.vstack(rows); res=linprog(-D.mean(0),A_ub=-D,b_ub=np.zeros(len(D)),bounds=[(-1,1)]*len(M),method='highs'); c=res.x
    print('A0=%.2f: largest mean of L\' over normalized monotone polynomials %.5f'%(A0,-res.fun),' + '.join('%.3f y^%d S1^%d S2^%d'%(c[i],*M[i]) for i in np.argsort(-abs(c))[:5] if abs(c[i])>1e-6),flush=True)
# 3. combinations B, R with polynomial corrections: coefficient test of the classification F=Phi(B,R), Phi_B,Phi_R>=0
yy=np.linspace(.02,.999,200)[:,None]; qq=np.geomspace(1e-6,1e3,200)[None]
for b,a in ((1,0),(0,1),(1,-.01),(-.01,1),(1,1)): print('b B + a R, (b,a)=',(b,a),'min over (y,q) of derivative/(1+q):%.4f'%((b*qq/yy+a*(1-yy))/(1+qq)).min())
# 4. exact cones
def series(name,sv,r):
    from scipy.interpolate import CubicSpline as CS
    f=CS(np.log(sv),np.log(r)); yv=f(np.log(sv),1); B=np.log(r/sv*yv); R=np.log(r/sv); o=np.argsort(-sv)
    k=slice(8,-8); print(name,'| toward vertex: min increment of B %.1e of R %.1e ; y at end %.4f ; slopes dB/dtau %.4f dR/dtau %.4f'%(np.diff(B[o][k]).min(),np.diff(R[o][k]).min(),yv[o][k][-1],-np.polyfit(np.log(sv[o][-30:-8]),B[o][-30:-8],1)[0],-np.polyfit(np.log(sv[o][-30:-8]),R[o][-30:-8],1)[0]))
p=np.array([-1,2,2])/3
def X(c,t): 
    w=lambda v:np.sqrt((c**2*v**(-2*p)).sum()); return np.array([c[i]*quad(lambda z:3*z*z*z**(-6*p[i])/w(z**3),0,t**(1/3),epsabs=1e-15,epsrel=1e-12)[0] for i in range(3)])
def kas(c,n=70):
    c=np.array(c,float); c/=np.linalg.norm(c); e1=np.cross(c,[0.3,.5,.8]); e1/=np.linalg.norm(e1); e2=np.cross(c,e1); h=1e-4; tv=np.geomspace(1e-7,1,n); r=[];sv=[]
    for t in tv:
        a=(X(c+h*e1,t)-X(c-h*e1,t))/(2*h)*t**p; b=(X(c+h*e2,t)-X(c-h*e2,t))/(2*h)*t**p; r.append(np.sqrt(np.linalg.norm(np.cross(a,b)))); sv.append(quad(lambda z:3*z*z/np.sqrt((c**2*z**(-6*p)).sum()),0,t**(1/3),epsabs=1e-30,epsrel=1e-12)[0])
    return np.array(sv),np.array(r)
series('Kasner, generic generator',*kas([.5,.6,.62])); series('Kasner, near the axis',*kas([1,.02,.01])); series('Kasner, equator',*kas([0,.6,.8]))
def schw(r0,l,sg):   # past cone of a point at areal radius r0, M=1, E=1; matrices a'=m, area radius^2=a1*a2; tidal w=3 M l^2/rho^5
    f=lambda s,z:[z[1],l*l/z[0]**3-3*l*l/z[0]**4,z[3],-3*l*l/z[0]**5*z[2],z[5],3*l*l/z[0]**5*z[4]]
    v=sg*np.sqrt(1-(1-2/r0)*l*l/r0**2); sv=np.geomspace(1e-4,3,200)*r0*.3; S=solve_ivp(f,[0,sv[-1]],[r0,v,0,1,0,1],t_eval=sv,rtol=1e-11,atol=1e-14); z=S.y; a=z[2]*z[4]; n=len(a) if (a>0).all() else int(np.argmax(a<=0)); return S.t[:n],np.sqrt(a[:n])
for r0,l,sg in ((.05,.02,1),(.5,.4,1),(3.5,2,1),(10,5,-1)): series('Schwarzschild M=1, vertex r=%.2f l=%.2f'%(r0,l),*schw(r0,l,sg))
s_=np.geomspace(1e-3,1,50); series('Minkowski',s_,s_)
