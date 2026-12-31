"""Checks for CSIGMA_NEAR.md. 1: exponents of p_sigma=0 rays of F(eps,c) against the full 4d null Hamiltonian.
2: circular null orbit in a static vacuum ball with regular axis (Weyl, two outer rods). 3: nu1+nu2<=1 for trace-free disconjugate systems."""
import sys,numpy as np,sympy as sp
sys.path.insert(0,'../exact')
from special import metric
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
print('--- 1. F(eps,c)')
X=sp.symbols('r x y s',real=True); r,x,y,s=X; P=sp.symbols('p0:4',real=True); e,c=sp.symbols('e c')
S=e*(x**2+y**2)+c*(x**2-y**2); g=metric(S,e); D=r**2+S**2; gi=g.inv().applyfunc(sp.simplify)
DH=sp.simplify(D*(sp.Matrix(P).T*gi*sp.Matrix(P))[0]); z=list(X)+list(P)
S_x,S_y=sp.diff(S,x),sp.diff(S,y); F_=r+e*S
for sg in (1,-1):
    W=(-sg*S_y,sg*S_x); red=(P[1]-P[0]*W[0])**2+(P[2]-P[0]*W[1])**2-4*F_*P[0]**2
    print('D*H at p_sigma=0 equals |p_x-p_r W|^2-4F p_r^2, sign',sg,':',sp.simplify(DH.subs(P[3],0)-red)==0)
f=[sp.diff(DH/2,v) for v in P]+[-sp.diff(DH/2,v) for v in X]
rhs=sp.lambdify(z+[e,c],f,'math',cse=True); Hn=sp.lambdify(z+[e,c],DH,'math')
J=np.array([[0,-1.],[1,0]])
def roots(ep,cc):
    M=np.diag([ep+cc,ep-cc]); I=np.eye(2)              # mu^2 - mu(1+2 eps J) - (eps-J)M = 0
    C=np.block([[np.zeros((2,2)),I],[(ep*I-J)@M,I+2*ep*J]]); return np.linalg.eig(C)
cstar=lambda ep: ep/np.hypot(1,ep) if ep>=.5 else (ep*ep+.25)/np.hypot(1,ep)
for ep,fr in ((1,0),(1,.3/cstar(1)),(1,.9),(1,.999),(1,1.05),(.3,.5),(.3,.95),(2,.6),(5,.9)):
    cc=fr*cstar(ep); w,V=roots(ep,cc); q=.25+ep**2; cp2=cc**2*(1+ep**2)
    nu2=np.roots([1,-(.5-2*ep**2),q*q-cp2]); pred=np.sort(np.abs(np.sqrt(nu2.astype(complex)).real))
    re=np.sort(w.real); i=np.where(w.real>.5+1e-9)[0]
    if len(i)==0: print(ep,'c/c*=%.3f'%fr,'Re mu',re,'-> roots on Re mu=1/2'); continue
    m=i[w.real[i].argmin()]; mu=w[m]; v=V[:2,m]
    # exact ray x=Re(lam^mu v), lam: 1 -> small; p_r=-1/(2 lam); lam negative side by reversing
    def st(l):
        xx=(l**mu*v).real; dx=(mu*l**(mu-1)*v).real; return xx,dx
    xx,dx=st(1.); Mx=np.diag([ep+cc,ep-cc]); pr=-.5
    ok=None
    for sg in (1,-1):
        Wv=sg*2*(J@(Mx@xx)); px=dx+pr*Wv; r0=dx@dx/(4*pr**2)-ep*(xx@Mx@xx)
        Y0=[r0,*xx,0,pr,*px,0]
        T=6.; R=solve_ivp(lambda t,Y:-np.exp(-t)*np.array(rhs(*Y,ep,cc)),[0,T],Y0,rtol=1e-11,atol=1e-15,method='DOP853')
        Y=R.y[:,-1]; xe=st(np.exp(-T))[0]; er=np.linalg.norm(Y[1:3]-xe)/np.linalg.norm(xe)
        if er<1e-4: ok=(sg,er,abs(Hn(*Y,ep,cc)))
    print(ep,'c/c*=%.3f'%fr,'Re mu',np.round(re,5),'formula 1/2+-',np.round(pred,5),'kappa=1/3+1/(3Re mu): %.4f'%(1/3+1/(3*mu.real)),'k*=%.1f'%(.5+(1+2*(1/3+1/(3*mu.real)))/(2/3-1/(3*mu.real))),'ray in 4d metric (sign,rel.err,H):',ok)
print('--- 2. Weyl: rods on a<|z|<a+2m, m=1; axis |z|<a regular; ring at z=0')
def U(rho,z,a,m=1.):
    o=0
    for s0 in (a+m,-a-m):
        R=np.hypot(rho,z-s0-m)+np.hypot(rho,z-s0+m); o+=.5*np.log((R-2*m)/(R+2*m))
    return o
for a in (1.,.5,.3,.2,.1,.05):
    G=lambda q:1-2*q*(U(q*1.0001,0,a)-U(q*.9999,0,a))/(q*2e-4)
    qs=np.geomspace(1e-3*a,50,4000); v=[G(q) for q in qs]; ro=[brentq(G,qs[i],qs[i+1]) for i in range(len(v)-1) if v[i]*v[i+1]<0]
    out=[]
    for q in ro:   # optical potential V=log(e^{2U}/rho): second derivatives; frequencies^2 along ring ~ V_rr, V_zz (same factor)
        h=1e-3*q; V=lambda p,zz:2*U(p,zz,a)-np.log(p); f0=V(q,0)
        out.append((round(q,4),'V_rr/V_zz=%.6f'%(((V(q+h,0)+V(q-h,0)-2*f0))/((V(q,h)+V(q,-h)-2*f0)))))
    print('a=%.2f'%a,out)
print('--- 3. y"=(1/4-S)y, tr S=0: sum of positive exponents over disconjugate samples')
rng=np.random.default_rng(1); best=0; n=0; bad=0; rk=0
for k in range(3000):
    A=rng.exponential(.35); om=rng.uniform(0,4); a0,a1,b1=rng.normal(size=3)*A
    def S_(t): a=a0+a1*np.cos(om*t); b=b1*np.sin(om*t); return np.array([[a,b],[b,-a]])
    W=np.eye(2)*3.; dt=.02; tr=[]; t=0
    f=lambda t,W:.25*np.eye(2)-S_(t)-W@W
    for i in range(6000):
        k1=f(t,W);k2=f(t+dt/2,W+dt/2*k1);k3=f(t+dt/2,W+dt/2*k2);k4=f(t+dt,W+dt*k3); W=W+dt/6*(k1+2*k2+2*k3+k4); t+=dt
        if np.abs(W).max()>1e3: break
        if t>20: tr.append(np.trace(W))
    else:
        n+=1; best=max(best,np.mean(tr)); bad+=np.mean(tr)>1+1e-3; continue
print('disconjugate',n,'of 3000; largest nu1+nu2 = %.5f; violations of <=1: %d'%(best,bad))
