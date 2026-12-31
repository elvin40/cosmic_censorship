"""Checks for MIXMASTER.md. Run: ../.venv/bin/python check.py  (relative to feedback/mixmaster)"""
import warnings; warnings.simplefilter('ignore')   # rejected trial steps overflow; fsolve stops at rounding level
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import fsolve

def ex(u): return np.array([-u, 1+u, u+u*u])/(1+u+u*u)

# ---- 1. curvature of Kasner by finite-free computation: tidal form on the null screen
import sympy as sp
def riem(p):
    t,x,y,z=sp.symbols('t x y z',positive=True); X=[t,x,y,z]
    g=sp.diag(-1,*[t**(2*q) for q in p]); gi=g.inv(); R4=range(4)
    G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in R4)/2 for c in R4] for b in R4] for a in R4]
    def Rud(a,b,c,d): return sp.diff(G[a][b][d],X[c])-sp.diff(G[a][b][c],X[d])+sum(G[a][c][e]*G[e][b][d]-G[a][d][e]*G[e][b][c] for e in R4)
    R=np.zeros((4,)*4)
    for a in R4:
        for b in R4:
            for c in R4:
                for d in R4: R[a,b,c,d]=float((g[a,a]*Rud(a,b,c,d)).subs(t,1))   # frame = coordinates at t=1
    eta=np.diag([-1,1,1,1]); ric=np.einsum('ab,acbd->cd',eta,R); assert abs(ric).max()<1e-12
    return R
rng=np.random.default_rng(1)
u=sp.Rational(5,2); D=1+u+u*u; p=[-u/D,(1+u)/D,(u+u*u)/D]
R=riem(p); pf=np.array(p,float); d=pf*(1-pf); err=0
for _ in range(200):
    n=rng.normal(size=3); n/=np.linalg.norm(n); e=np.cross(n,rng.normal(size=3)); e/=np.linalg.norm(e); w=np.cross(e,n)
    k=np.r_[1,n]; E=np.r_[0,e]
    err=max(err,abs(np.einsum('abcd,a,b,c,d',R,E,k,E,k)-(d@e**2-d@w**2)))
print("1. null tidal form = d(e,e)-d(w,w): max error %.1e"%err); assert err<1e-12
print("   d_i-d_j=(p_i-p_j)p_k:",np.allclose(d[0]-d[1],(pf[0]-pf[1])*pf[2]))

# ---- 2. four-point identity (second difference of squared separations), independent of the Jacobi expansion
def integ(p,P,t1,t2):   # unit timelike geodesic, conserved momenta P
    f=lambda t: np.sqrt(1+np.sum(P**2*t**(-2*p)))
    dx=np.array([quad(lambda t: P[i]*t**(-2*p[i])/f(t),t1,t2,epsabs=1e-13,epsrel=1e-13)[0] for i in range(3)])
    return dx, quad(lambda t:1/f(t),t1,t2,epsabs=1e-13,epsrel=1e-13)[0]
def F(p,A,B,P0):
    P=fsolve(lambda P:(integ(p,P,A[0],B[0])[0]-(B[1:]-A[1:]))*1e3,P0,xtol=1e-14); return integ(p,P,A[0],B[0])[1]**2
def four(p,P,e_axis,eps,t1=.6,t2=1.,uu=.8,tt=.4,r=.2):
    # parameter measured from the later end b (t2), as in the text
    Dn=integ(p,P,t1,t2)[1]
    def point(l):
        from scipy.optimize import brentq
        s=brentq(lambda s:integ(p,P,s,t2)[1]-l*Dn,t1-.05,t2) if l>0 else t2
        return np.r_[s,-integ(p,P,s,t2)[0]] if l>0 else np.r_[t2,0,0,0]
    q=point(uu); T=q[0]
    v=np.array([np.sqrt(1+np.sum(P**2*T**(-2*p))),*(P*T**(-p))])            # orthonormal frame
    h=np.array(e_axis,float); eta=np.array([-1,1,1,1]); hh=np.r_[0,h]
    e=hh+(eta*v)@hh*v; e/=np.sqrt((eta*e)@e)                                # unit, orthogonal to v
    def rhs(s,y):
        t,x=y[0],y[1:4]; dt,dx=y[4],y[5:]
        return np.r_[dt,dx,-np.sum(p*t**(2*p-1)*dx**2),-2*p/t*dt*dx]
    y0=np.r_[q,e[0],e[1:]*T**(-p)]
    B=solve_ivp(rhs,(0,eps*Dn),y0,rtol=1e-12,atol=1e-14).y[:4,-1]
    f=[F(p,B,point(l),P)/Dn**2 for l in (tt-r,tt,tt+r)]
    return (f[0]-2*f[1]+f[2]-2*r*r)/(eps**2/2)       # = second difference of H; zero in flat space
for name,pp,P,ax in [("Kasner u=5/2, at rest",ex(2.5),np.zeros(3),[1,0,0]),
      ("Kasner u=5/2, boosted, generic direction",ex(2.5),np.array([2.,3.,4.]),[1,0,0]),
      ("Kasner u=5/2, middle axis transverse",ex(2.5),np.array([3.,0.,4.]),[0,1,0]),
      ("control u=1, boost 1 along the axis",ex(1.),np.array([1.,0,0]),[0,1,0]),
      ("control u=1, boost 10 along the axis",ex(1.),np.array([10.,0,0]),[0,1,0]),
      ("control u=1, boost 40 along the axis",ex(1.),np.array([40.,0,0]),[0,1,0]),
      ("control flat (1,0,0)",np.array([1.,0,0]),np.array([1.,.5,0]),[0,0,1])]:
    print("2. %-42s eps=.05: %+.5f  eps=.025: %+.5f"%(name,four(pp,P,ax,.05),four(pp,P,ax,.025)))

# ---- 3. Bianchi IX toward the singularity: dt = abc d(eta), y = (ln a_i, derivatives, t)
def rhs(h,y):
    A=np.exp(2*y[:3]); 
    dd=[.5*((A[(i+1)%3]-A[(i+2)%3])**2-A[i]**2) for i in range(3)]
    return np.r_[y[3:6],dd]
def con(y):
    A=np.exp(2*y[:3]); v=y[3:6]
    return v[0]*v[1]+v[1]*v[2]+v[2]*v[0]-.25*(A@A-2*(A[0]*A[1]+A[1]*A[2]+A[2]*A[0]))
l=np.array([-.2,-.5,-.9]); v=np.array([-.31,.9,0.])
v[2]=(-con(np.r_[l,0,0,0])-v[0]*v[1])/(v[0]+v[1])   # solve the constraint
y0=np.r_[l,v]; assert abs(con(y0))<1e-13
if y0[3:].sum()<0: y0[3:]*=-1
s=solve_ivp(rhs,(0,-3e5),y0,method='DOP853',rtol=1e-11,atol=1e-12)
V=s.y[:3].sum(0); L=s.y[3:].sum(0)                     # L=(abc)'/(abc)=d(abc)/dt, so V/t ~ L between bounces
print("3. constraint/L^2 at end: %.1e, steps %d, ln(volume) from %.1f to %.1f"%(abs(con(s.y[:,-1]))/L[-1]**2,s.t.size,V[0],V[-1]))
seen=[]
for i in range(3):
    x=s.y[i]
    for j in range(1,x.size-1):
        if x[j]>x[j-1] and x[j]>=x[j+1]: seen.append((-s.t[j],i+1,np.exp(x[j])))
seen.sort(); print("   successive maxima (axis, a_max):",[(i,float("%.2g"%m)) for _,i,m in seen])
# epochs: midpoints between maxima; exponents and scaled structure constants
print("   epochs: u, (V/t), largest |n_i|/theta")
for (e1,_,_),(e2,_,_) in zip(seen,seen[1:]):
    j=np.argmin(abs(-s.t-(e1+e2)/2)); q=np.sort(s.y[3:,j]/L[j]); uu=-q[1]/q[0]-1 if q[0]<0 else np.nan
    n=np.exp(2*s.y[:3,j]).max()/L[j]
    uK=q[2]/q[1]; print("     u=%.3f  V'=%.3g  n=%.1e  exponents %s"%(uK,L[j],n,np.round(q,4)))
