"""LHS = 3 int phi Q(DT,T,T) for the time function t of WAVE coordinates, on two exact vacuum families, against K, kappa, ell.
LHS computed twice: directly, and as -int d_a phi Q^a_TTT (divergence identity)."""
import numpy as np, sympy as sp, itertools
from scipy.integrate import solve_ivp
eps=np.zeros((4,)*4)
for p in itertools.permutations(range(4)): eps[p]=round(np.linalg.det(np.eye(4)[list(p)]))
o=lambda s,*a:np.einsum(s,*a,optimize=True)
def geom(g,d,dd):  # d[...,c,a,b]=d_c g_ab ; dd[...,c,e,a,b]
    gi=np.linalg.inv(g); sg=np.sqrt(-np.linalg.det(g))
    Gl=.5*(o('...abc->...cab',d)+o('...bac->...cab',d)-d)            # Gl[c,a,b]=Gamma_{c,ab}
    # R_abcd = 1/2(d_b d_c g_ad + d_a d_d g_bc - d_a d_c g_bd - d_b d_d g_ac) + g^{ef}(G_{e,bc}G_{f,ad}-G_{e,bd}G_{f,ac})
    R=.5*(o('...bcad->...abcd',dd)+o('...adbc->...abcd',dd)-o('...acbd->...abcd',dd)-o('...bdac->...abcd',dd))
    R=R+o('...ef,...ebc,...fad->...abcd',gi,Gl,Gl)-o('...ef,...ebd,...fac->...abcd',gi,Gl,Gl)
    Ric=o('...ac,...abcd->...bd',gi,R)
    n=1/np.sqrt(-gi[...,0,0]); Tl=np.zeros(g.shape[:-1]); Tl[...,0]=-n; Tu=o('...ab,...b->...a',gi,Tl)
    dgi=-o('...ax,...cxy,...yb->...cab',gi,d,gi); dn=.5*n[...,None]**3*dgi[...,:,0,0]
    dT=np.zeros(g.shape); dT[...,:,0]=-dn; DT=dT-o('...cab,...c->...ab',Gl,Tu)   # Gamma^c_ab T_c = Gamma_{c,ab}T^c
    # contract last pair slots with T first: A_{ae f}=R_{aecf}T^c
    A=o('...aecf,...c->...aef',R,Tu); eM=eps*sg[...,None,None,None,None]
    S=.5*o('...abmn,...mx,...ny,...xycd->...abcd',eM,gi,gi,R); B=o('...aecf,...c->...aef',S,Tu)
    q=sum(o('...aef,...bxy,...ex,...fy->...ab',X,X,gi,gi) for X in (A,B))
    qu=o('...ax,...by,...xy->...ab',gi,gi,q)
    return dict(R=R,Ric=Ric,sg=sg,bulk=3*o('...ab,...ab->...',qu,DT)*sg,cur=o('...ab,...b->...a',qu,Tl)*sg[...,None])
def gl(n,a,b): x,w=np.polynomial.legendre.leggauss(n); return .5*(b-a)*x+.5*(a+b),.5*(b-a)*w
def run(metric,nt,nz,nx):
    t,wt=gl(nt,0,1); z,wz=gl(nz,-1,1); x,wx=gl(nx,-1,1)
    Z,X,Y=np.meshgrid(z,x,x,indexing='ij'); W=wz[:,None,None]*wx[None,:,None]*wx[None,None,:]
    chi=lambda s:(1-s**2)**4; dchi=lambda s:-8*s*(1-s**2)**3
    L1=L2=ell2=0; ka=K=KR=C0=ric=0
    for ti,wi in zip(t,wt):
        g,d,dd=metric(ti,X,Y,Z); G=geom(g,d,dd); s=2*ti-1
        c=[chi(X),chi(Y),chi(Z)]; dc=[dchi(X),dchi(Y),dchi(Z)]; ph=chi(s)*c[0]*c[1]*c[2]
        dph=[2*dchi(s)*c[0]*c[1]*c[2],chi(s)*dc[0]*c[1]*c[2],chi(s)*c[0]*dc[1]*c[2],chi(s)*c[0]*c[1]*dc[2]]
        L1+=wi*np.sum(W*ph*G['bulk']); L2-=wi*sum(np.sum(W*dph[a]*G['cur'][...,a]) for a in range(4))
        n1=(d**2).sum((-1,-2,-3)); n2=(dd**2).sum((-1,-2,-3,-4)); r2=(G['R']**2).sum((-1,-2,-3,-4))
        ka=max(ka,np.sum(W*n1)**.5); ell2+=wi*n1.max(); K=max(K,np.sum(W*(n2+r2))); KR=max(KR,np.sum(W*r2))
        C0=max(C0,abs(g-np.diag([-1,1,1,1])).max()); ric=max(ric,abs(G['Ric']).max()/r2.max()**.5)
    return L1,L2,ka,ell2**.5,K,KR,C0,ric
def show(name,r):
    L1,L2,ka,l,K,KR,C0,ric=r
    print(f'{name:26} LHS {L1: .3e} (div. form {L2: .3e}) kappa {ka:.2e} ell {l:.2e} K {K:.2e} curv.part {KR:.2e} |g-eta| {C0:.2f} Ric/R {ric:.0e} | LHS/(K kappa) {abs(L1)/K/ka:.1e}  LHS/(K(1+ell)^2 kappa^(1/451)) {abs(L1)/(K*(1+l)**2*ka**(1/451)):.1e}')
# ---- plane wave: -2du dv+f^2dx^2+h^2dy^2, f''=Pf, h''=-Ph ; harmonic v'=v+alpha(u)(x^2+y^2)/2, alpha(1/f^2+1/h^2)=(fh)'/(fh)
f,fp,h,hp,u,x,y,A,nu=sp.symbols('f fp h hp u x y A nu'); P=A*sp.cos(nu*u)
D=lambda e:sp.diff(e,u)+sp.diff(e,f)*fp+sp.diff(e,fp)*P*f+sp.diff(e,h)*hp-sp.diff(e,hp)*P*h
al=(fp/f+hp/h)/(1/f**2+1/h**2); al1=D(al)
# coordinates (t,x,y,z), u=(t-z)/sqrt2; ds2=-dt2+dz2+al'(x2+y2)du2+2al(x dx+y dy)du+f2dx2+h2dy2
s2=sp.sqrt(2); du=[1/s2,0,0,-1/s2]; g=sp.zeros(4); g[0,0]=-1; g[3,3]=1; g[1,1]=f**2; g[2,2]=h**2
for a in range(4):
    for b in range(4):
        g[a,b]+=al1*(x**2+y**2)*du[a]*du[b]+al*((x if a==1 else y if a==2 else 0)*du[b]+(x if b==1 else y if b==2 else 0)*du[a])
def pd(e,c): return {0:lambda:D(e)/s2,3:lambda:-D(e)/s2,1:lambda:sp.diff(e,x),2:lambda:sp.diff(e,y)}[c]()
ent=[]; idx=[(a,b) for a in range(4) for b in range(a,4)]
for a,b in idx:
    e=g[a,b]; d1=[pd(e,c) for c in range(4)]; ent+= [e]+d1+[pd(d1[c],k) for c in range(4) for k in range(4)]
F=sp.lambdify((f,fp,h,hp,u,x,y,A,nu),ent,cse=True)
def plane(Av,nv):
    sol=solve_ivp(lambda s,q:[q[1],Av*np.cos(nv*s)*q[0],q[3],-Av*np.cos(nv*s)*q[2]],(-.8,1.5),[1,0,1,0],method='DOP853',rtol=1e-11,atol=1e-13,dense_output=True)
    def m(t,X,Y,Z):
        U=(t-Z)/2**.5; q=sol.sol(U.ravel()).reshape((4,)+U.shape); v=F(*q,U,X,Y,Av,nv); sh=U.shape
        G=np.zeros(sh+(4,4)); d=np.zeros(sh+(4,)*3); dd=np.zeros(sh+(4,)*4)
        for j,(a,b) in enumerate(idx):
            c=v[21*j:21*j+21]
            for (p,r) in {(a,b),(b,a)}:
                G[...,p,r]=c[0]
                for k in range(4): d[...,k,p,r]=c[1+k]
                for k in range(16): dd[...,k//4,k%4,p,r]=c[5+k]
        return G,d,dd
    m.sol=sol; return m
print('PLANE WAVE slabs, P(u)=A cos(nu u)')
for Av,nv in ((.2,2),(.2,8),(.2,32),(.8,8),(.8,32),(3.2,32)): show(f'A={Av} nu={nv}',run(plane(Av,nv),40 if nv<20 else 56,64 if nv<20 else 96,6))
print('KASNER slabs, wave coordinates: g=-e^{2 e t}dt^2+sum e^{2 p_i e t}dx_i^2, e=1/t0')
def kas(p,e):
    k=np.array([2*e]+[2*e*q for q in p]); sgn=np.array([-1,1,1,1])
    def m(t,X,Y,Z):
        sh=X.shape; G=np.zeros(sh+(4,4)); d=np.zeros(sh+(4,)*3); dd=np.zeros(sh+(4,)*4)
        for a in range(4):
            v=sgn[a]*np.exp(k[a]*t); G[...,a,a]=v; d[...,0,a,a]=k[a]*v; dd[...,0,0,a,a]=k[a]**2*v
        return G,d,dd
    return m
for p in ((-1/3,2/3,2/3),(-2/7,3/7,6/7)):
    for e in (.3,.1,.03,.01): show(f'p1={p[0]:.3f} 1/t0={e}',run(kas(p,e),24,12,12))
print('FREQUENCY SHIFT of a transverse null ray (Rosen form, T=(d_u+d_v)/sqrt2): net shift against the integral of |d log w|')
# initial slopes f'=-h'=(A/nu) sin(nu u0): no drift of f, h, so only the frequencies ~nu and the second-order part A^2/nu^2 remain
def shift(Av,nv):
    u0=-.8; k=Av/nv*np.sin(nv*u0); s=np.linspace(u0,1.5,40001)
    q=solve_ivp(lambda s,q:[q[1],Av*np.cos(nv*s)*q[0],q[3],-Av*np.cos(nv*s)*q[2]],(u0,1.5),[1,k,1,-k],method='DOP853',rtol=1e-11,atol=1e-13,t_eval=s).y
    w=np.log(.5/q[0]**2+1.0); return np.ptp(w),abs(np.diff(w)).sum()
for lab,L in (('curvature fixed',((.8,8),(.8,32),(.8,128),(.8,512))),('first derivatives fixed, K -> infinity',((.8,8),(3.2,32),(12.8,128),(51.2,512)))):
    print(' ',lab)
    for Av,nv in L:
        a,b=shift(Av,nv); print(f'    A={Av} nu={nv}: |k|~A/nu={Av/nv:.1e}; sup|shift| {a:.2e}; total variation {b:.2e}; ratio {a/b:.3f}')
