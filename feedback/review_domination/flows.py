"""Finite-dimensional test systems for Theorem 1 of DOMINATION, with all analog structures.
Base flow z'=f(z) in time s; scale L with (log L)'=-c(z); central time du=L ds; singular time u_*=u+int L ds.
Perturbation at fixed u: (xi,sig), sig=delta log L:  xi'=Df xi-sig f,  sig'=-grad c.xi+c sig.  Exact solutions: E=(f,-c)/L (change of u_*; rate 1 if c=1), and (f,0) if c=1 (translation of T).
Cone data = (z,L); scale R=L exp(-G(z)).  -DlogR(D) = -sig+grad G.xi.
v = leading direction, from a random vector pushed along a long orbit in S.  Suspensions: phi'=1/roof, jump map F at phi=1, tested on the section.
Printed: rate of v and of E per unit T; min sin of the angle (v,E); LP value max_G min_S(-DlogR(v)) over |coefficients|<=1 (zero: (H2) impossible in the trial space); fraction of random data near S after n steps."""
import numpy as np; from scipy.optimize import linprog
rng=np.random.default_rng(0)
def lp(V,Gr):                            # V: n x (d+1) unit vectors, Gr: n x nb x d gradients of the trial functions
    n,nb=Gr.shape[:2]; A=np.einsum('nbd,nd->nb',Gr,V[:,:-1]); r=linprog(np.r_[np.zeros(nb),-1],A_ub=np.c_[-A,np.ones(n)],b_ub=-V[:,-1],bounds=[(-1,1)]*nb+[(None,None)],method='highs'); return r.x[-1]
def lpboth(V,Gr): return max(lp(V,Gr),lp(-V,Gr))   # orientation of v free (one sign for all of S)
unit=lambda v:v/np.linalg.norm(v)
def poly(z,deg):                         # gradients of monomials
    d=len(z); from itertools import product; ex=[e for e in product(range(deg+1),repeat=d) if 0<sum(e)<=deg]; out=[]
    for e in ex: out.append([e[j]*np.prod([z[k]**(e[k]-(k==j)) for k in range(d) if e[k]-(k==j)>0]) if e[j] else 0. for j in range(d)])
    return np.array(out,float)
def report(nm,rv,ang,c,fr,txt): print('%-46s rate v %-7s |sin(v,E)| >= %-6s LP %-7s | data near S: %-22s| %s'%(nm,rv,ang,c,fr,txt),flush=True)
# 1,2,7: S={0}
for lam,txt in ((2.,'(H1),(H2) hold; (H3) fails for each R (S stationary), its alternative E not in C holds; meagre, correct'),(.5,'E leads: case (a) of Prop. 2; (H3) fails; no conclusion, although {x=0} is meagre')):
    v=np.array([1.,0,0]) if lam>1 else np.array([0,0,-1.]); report('fixed point, x\'=%.1fx, y\'=-y'%lam,lam if lam>1 else 1,1. if lam>1 else 0.,'%.2f'%lpboth(v[None],np.array([[[1.,0],[0,1.]]])),'codim 1 (exact)',txt)
report("neutral x'=x^2, y'=2y",2,1.,'%.2f'%lpboth(np.array([[0,1.,0]]),np.array([[[1.,0],[0,1.]]])),'{y=0,x<=0} (exact)','(H1),(H2) hold with v=d_y; alternative of (H3); meagre, correct')
# 3: periodic orbit phi'=1, x'=(2+cos phi)x, y'=-y ; R=L exp(-Kx-3 cos(phi)) breathes
ph=np.linspace(0,2*np.pi,200); V=np.tile([0,1.,0,0],(200,1)); dR=-1+3*np.sin(ph); report('periodic orbit',2.,1.,'%.2f'%lpboth(V,np.tile(np.eye(3)[None],(200,1,1))),'codim 1 (exact)','(H3) literally: max dlogR/dT = %.1f > 0; meagre, correct'%dR.max())
# suspensions: maps (x,y)->F, roof tau, c=1
def susp(F,DF,z,n,tau,c=None,dc=None):   # push vector and E; one step: roof tau (z frozen, phi'=1/tau), then jump. perturbation (xi, dphi, sig)
    D=rng.normal(size=len(z)+2); Z=[];VV=[];lg=0.;T=0.;an=[]
    for i in range(n):
        ci=c(z) if c else 1.; gc=dc(z) if dc else 0*z; e=np.exp(ci*tau); s0=D[-1]; xi=D[:-2]
        # sig'=c sig-gc.xi (s-time), dphi'=-sig/tau
        k=gc@xi/ci; s1=(s0-k)*e+k; dphi=D[-2]-((s0-k)*(e-1)/ci+k*tau)/tau; D=np.r_[DF(z)@xi,dphi,s1]; z=F(z); q=np.linalg.norm(D); D/=q; lg+=np.log(q); T+=ci*tau   # T = -log(u_*-u) up to a bounded term
        if i>40: E=unit(np.r_[0*z,1/tau,-(c(z) if c else 1.)]); Z.append(z); VV.append(D.copy()); an.append(np.sqrt(max(0,1-(D@E)**2)))
    return np.array(Z),np.array(VV),lg/T,min(an)
def horseshoe(n):
    b=rng.integers(0,2,n+80); f=lambda z,k:None; X=[]; x=sum(b[40+j]*2/3**(j+1) for j in range(38)); y=sum(b[39-j]*2/3.**(j+1) for j in range(38)); return b,x,y
b=rng.integers(0,2,3000); xs=[sum(b[i+j]*2/3**(j+1) for j in range(30)) for i in range(40,2900)]; ys=[sum(b[i-1-j]*2/3.**(j+1) for j in range(30)) for i in range(40,2900)]
Zh=np.c_[xs,ys]; Gr=np.array([poly(z,3) for z in Zh[:600]]); V=np.tile([1.,0,0],(600,1))
P=rng.random(10**6); fr=[]; 
for i in range(12): P=np.where(P<=1/3,3*P,np.where(P>=2/3,3*P-2,-9)); P=P[P>-1]; fr.append(len(P)/1e6)
report('horseshoe (x3), roof 0.5','%.2f'%(np.log(3)/.5),1.,'%.2f'%lpboth(V,Gr),'%.4f after 12 (2/3)^12=%.4f'%(fr[-1],(2/3)**12),'(H1),(H2) hold; alternative of (H3); meagre, correct')
sol=lambda z:np.array([2*z[0]%(2*np.pi),z[1]/4+np.cos(z[0])/2,z[2]/4+np.sin(z[0])/2]); Dsol=lambda z:np.array([[2,0,0],[-np.sin(z[0])/2,.25,0],[np.cos(z[0])/2,0,.25]])
def trig(z): 
    out=[]
    for k in range(5):
        for p in ((0,0),(1,0),(0,1),(1,1),(2,0),(0,2)):
            for fn,df in ((np.cos,lambda t:-np.sin(t)),(np.sin,np.cos)):
                w=z[1]**p[0]*z[2]**p[1]; g=[k*df(k*z[0])*w, p[0]*z[1]**max(p[0]-1,0)*z[2]**p[1]*fn(k*z[0]) if p[0] else 0, p[1]*z[2]**max(p[1]-1,0)*z[1]**p[0]*fn(k*z[0]) if p[1] else 0]
                if np.any(g): out.append(g)
                elif k or any(p): out.append([0,0,0])
    return np.array(out,float)
for tau,c,dc,nm in ((.5,None,None,'solenoid, roof 0.5'),(.5,lambda z:1+.5*np.cos(z[0]),lambda z:np.array([-.5*np.sin(z[0]),0,0]),'solenoid, roof 0.5, c=1+0.5cos'),(1.,None,None,'solenoid, roof 1 (rate log 2 < 1)')):
    Z,V,rt,an=susp(sol,Dsol,np.array([1.,.1,.2]),6000 if tau<1 else 200,tau,c,dc) if 1 else 0
    if tau<1:
        V=V*np.sign(V[:,:1]); Gr=np.array([np.c_[g:=trig(z),np.zeros(len(g))] for z in Z]); val='%.3f'%lpboth(V,Gr); txt='(H1) holds, growth above 1; (H2) impossible; open basin, no contradiction'
    else: val='1 (R=L)'; txt='leading direction = E: case (a), (H1),(H2) hold with R=L, (H3) fails; open basin, no contradiction'
    report(nm,'%.2f'%rt,'%.2f'%an,val,'1 (attractor)',txt)
# closed curve: image of the core circle is a closed curve with tangent in the cone, so the integral of dlogR over it is 0 for every R
w=np.linspace(0,2*np.pi,4001); C=np.array([w,0*w,0*w]); 
for _ in range(5): C=np.array([2*C[0],C[1]/4+np.cos(C[0])/2,C[2]/4+np.sin(C[0])/2])
print('  solenoid: image of the core circle after 5 steps: closed (gap %.0e), total angle %.0f*2pi, so log R returns to its value while it should decrease'%(np.linalg.norm(C[1:,0]-C[1:,-1]),C[0,-1]/2/np.pi))
# 6: attracting May-Leonard cycle, speed k: growth 0.2k, contraction 0.5k, k
from scipy.integrate import solve_ivp
al,be=.8,1.5
for k in (10.,2.):
    f=lambda x:k*x*(1-x-al*np.roll(x,-1)-be*np.roll(x,-2))
    def Df(x):
        J=-np.diag(k*x); 
        for i in range(3): J[i,(i+1)%3]-=k*al*x[i]; J[i,(i+2)%3]-=k*be*x[i]
        return J+np.diag(k*(1-x-al*np.roll(x,-1)-be*np.roll(x,-2)))
    # connecting orbit: leaves (1,0,0)-type equilibrium along its growing direction
    for i in range(3):
        for j in range(3):
            if i!=j and k*(1-(al if (j+1)%3==i else be))>0: z0=np.eye(3)[i]; g=j
    lamb=k*(1-al); J=Df(z0); w,U=np.linalg.eig(J); u=U[:,np.argmax(w.real)].real; u*=np.sign(u[g]); 
    s=solve_ivp(lambda t,X:np.r_[f(X[:3]),Df(X[:3])@X[3:6]-X[6]*f(X[:3]),X[6],Df(X[:3])@X[7:10]-X[10]*f(X[:3]),X[10]],(0,140/k),np.r_[z0+1e-6*u,f(z0+1e-6*u),0,f(z0+1e-6*u),-1],rtol=1e-10,atol=1e-14,dense_output=True)
    n1=np.linalg.norm(s.y[3:7],axis=0); n2=np.linalg.norm(s.y[7:11],axis=0); X=rng.random((40,3))
    for _ in range(int(400*k)): X=X+.1/k*f(X.T.copy()).T if 0 else X+.1/k*np.array([f(x) for x in X]) if _<4000 else X
    dist=np.minimum.reduce([X.min(1)]); print('May-Leonard cycle, speed %g: growth %.1f at each equilibrium. d_T z on the connection: grows at rate %.1f backward end, size %.1e -> max %.1e -> %.1e, while E grows by %.1e. fraction of 40 starts near the cycle: %.2f'%(k,lamb,lamb,n1[0],n1.max(),n1[-1],n2[-1]/n2[0],(X.min(1)<1e-3).mean()),flush=True)
print('  speed 10: the leading direction on the connection is d_T z, it decays at the forward end: by Lemma 1 of the review (H1) fails. speed 2: growth 0.4 < 1, E leads everywhere: case (a), (H3) fails. Open basin in both cases, no contradiction.')
