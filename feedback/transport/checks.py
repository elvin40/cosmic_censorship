import numpy as np, sympy as sp
from itertools import product
# ---------- 1. weights of the quadratic term for two waves in a cone of opening Th; coords (u,v,x,y), g=-2dudv+dx^2+dy^2
m=np.zeros((4,4)); m[0,1]=m[1,0]=-1; m[2,2]=m[3,3]=1
def ricci(g,d,dd):            # d[c,a,b]=d_c g_ab ; dd[c,d,a,b]
    gi=np.linalg.inv(g); L=.5*(np.einsum('bac->abc',d)+np.einsum('cab->abc',d)-d)  # Gamma_{a,bc}
    G=np.einsum('ad,dbc->abc',gi,L); dgi=-np.einsum('ab,ebc,cd->ead',gi,d,gi)
    dL=.5*(np.einsum('ebac->eabc',dd)+np.einsum('ecab->eabc',dd)-dd)
    dG=np.einsum('ead,dbc->eabc',dgi,L)+np.einsum('ad,edbc->eabc',gi,dL)
    return np.einsum('aabc->bc',dG)-np.einsum('baac->bc',dG)+np.einsum('aad,dbc->bc',G,G)-np.einsum('abd,dac->bc',G,G)
def wave(kx,ky,pol,ph):       # k_u=1; harmonic, trace-free, h_uu=h_uA=0
    k=np.array([1,(kx*kx+ky*ky)/2,kx,ky]); e=lambda A:np.array([0,k[2+A],1-A,A],float)
    e1,e2=e(0),e(1); H=pol[0]*(np.outer(e1,e1)-np.outer(e2,e2))+pol[1]*(np.outer(e1,e2)+np.outer(e2,e1))
    assert abs(m@k@H).max()<1e-12
    return H*np.cos(ph), -np.einsum('c,ab->cab',k,H)*np.sin(ph), -np.einsum('c,d,ab->cdab',k,k,H)*np.cos(ph)
rng=np.random.default_rng(1); w=np.array([0,2,1,1])
def quad(Th,trials=200):
    out=np.zeros((4,4))
    r=np.random.default_rng(1)
    for _ in range(trials):
        a=wave(*(Th*r.uniform(-1,1,2)),r.normal(size=2),r.uniform(0,7)); b=wave(*(Th*r.uniform(-1,1,2)),r.normal(size=2),r.uniform(0,7))
        h=[p+q for p,q in zip(a,b)]; R=lambda s:ricci(m+s*h[0],s*h[1],s*h[2]); s=1e-3
        out=np.maximum(out,abs(R(s)+R(-s))/2/s**2)
    return out
print("1. max quadratic part of Ricci, waves with |h|,k_u~1 in cone Theta; and fitted exponent")
q=[quad(t) for t in (.2,.1,.05)]
for (a,b),n in {(0,0):'uu',(0,2):'uA',(2,2):'AA',(2,3):'xy',(0,1):'uv',(1,2):'vA'}.items():
    print(f"  {n}: "+" ".join(f"{x[a,b]:.3e}" for x in q)+f"  exponent {np.log2(q[1][a,b]/q[2][a,b]):.3f}  covariance predicts {w[a]+w[b]}")
# ---------- 2. signs of the fluxes
pu,pv,pA,c=sp.symbols('pu pv pA c'); gi=sp.Matrix([[0,-1,0],[-1,0,0],[0,0,1]]); p=sp.Matrix([pu,pv,pA]); X=sp.Matrix([1,c,0])
Q=(p.T*gi*p)[0]; J=(gi*p)*(X.T*p)[0]-X*Q/2
print("2. J^v =",sp.expand(J[1]),"  J^u =",sp.expand(J[0]))
# ---------- 3. exact colliding plane waves: ds^2=-2e^-M dudv+e^-U(e^V dx^2+e^-V dy^2)
def collide(a,b,nu,mu,L=1.,n=4001,prof='smooth'):
    s=np.linspace(0,L,n); ds=s[1]-s[0]; bump=np.where((s>0)&(s<L),np.sin(np.pi*s/L)**8,0)
    Vu=a*bump*np.cos(nu*s) if prof=='smooth' else a*((s>.3)&(s<.6))*1.
    Vv=b*bump*np.cos(mu*s)
    def P(f):
        p=np.ones(n);d=0.
        for i in range(n-1):
            d2=-.25*f[i]**2*p[i]; p[i+1]=p[i]+ds*d+.5*ds*ds*d2; d+=.5*ds*(d2-.25*f[i+1]**2*p[i+1])
        return p
    F,G=P(Vu)**2,P(Vv)**2
    Fu,Gv=np.gradient(F,ds,edge_order=2),np.gradient(G,ds,edge_order=2)
    # characteristic scheme in v for A=V_u, B=V_v:  A_v=(U_u B+U_v A)/2 , B_u = same
    A=Vu.copy(); psi0=A*np.sqrt(F); 
    def Bof(A,j):            # solve B_u=(U_u B+U_v A)/2 along u, trapezoid
        E=F+G[j]-1; Uu=-Fu/E; Uv=-Gv[j]/E
        # integrating factor e^{-U/2}: d_u(sqrt(E) B)=sqrt(E) U_v A/2
        r=np.sqrt(E)*Uv*A/2; I=np.concatenate([[0],np.cumsum((r[1:]+r[:-1])/2)*ds])
        return (I+np.sqrt(E[0])*Vv[j])/np.sqrt(E),E,Uu,Uv
    def rhs(A,j):
        B,E,Uu,Uv=Bof(A,j); return (Uu*B+Uv*A)/2
    for j in range(n-1):
        k1=rhs(A,j); k2=rhs(A+ds*k1,j+1); A=A+ds*(k1+k2)/2
    E=F+G[-1]-1
    return s,ds,psi0,A*np.sqrt(E),E.min()
def high(f,ds,N):
    n=8*len(f); fh=np.fft.rfft(f,n); k=2*np.pi*np.fft.rfftfreq(n,ds); W=1/(1+(k/N)**-16.) if True else 0
    return np.sqrt((abs(fh[1:]*W[1:])**2).sum())/np.sqrt((abs(fh)**2).sum())
import warnings; warnings.filterwarnings('ignore')
print("3a. collision, smooth packets a=b=2: relative energy^(1/2) above N=2nu, before / after; product with nu")
for nu in (20,40,80,160):
    s,ds,p0,p1,E=collide(2,2,nu,nu); x=high(p1,ds,2*nu)
    print(f"  nu={nu:4d} before {high(p0,ds,2*nu):.2e} after {x:.2e}  after*nu={x*nu:.3f}  min e^-U={E:.3f}")
print("3a'. created part psi(after)-psi(before), content above N=1.5nu relative to ||psi||")
for nu in (40,80,160,320):
    s,ds,p0,p1,E=collide(2,2,nu,3,n=8001); n=8*len(p0); k=2*np.pi*np.fft.rfftfreq(n,ds); z=lambda f:np.sqrt((abs(np.fft.rfft(f,n))**2*(k>1.5*nu)).sum())
    t=np.sqrt((abs(np.fft.rfft(p0,n))**2).sum()); chi=np.where((s>0)&(s<1),np.exp(-.05/np.maximum(s*(1-s),1e-9)),0); xs=z(chi*(p1-p0))/t; x=z(p1-p0)/t; print(f"  nu={nu:4d} created {x:.3e}  created*nu^.5={x*nu**.5:.3e} | with smooth cutoff in u: {xs:.3e}  *nu={xs*nu:.3e}")
print("3b. rough profile (jump of V_u), low-frequency opposing wave b=2: content above N, before and after")
s,ds,p0,p1,E=collide(2,2,0,3,prof='step',n=8001)
c0=(p0@p1)/(p0@p0)
sm=lambda f,N:(lambda n:np.sqrt(((abs(np.fft.rfft(f,n))*(2*np.pi*np.fft.rfftfreq(n,ds)>N))**2).sum()/n*2))(8*len(f))
print("   N:      ",[25,50,100,200]); print("   incoming",[f"{sm(p0,N):.3e}" for N in (25,50,100,200)]); print("   outgoing",[f"{sm(p1,N):.3e}" for N in (25,50,100,200)])
print("   ratio out/in",[f"{sm(p1,N)/sm(p0,N):.5f}" for N in (25,50,100,200)])
print("3c. growth of H^2=int (d_u^3 h)^2 in a head-on collision, unit duration, amplitude a'=a=b (bound C a')")
for a in (.05,.1,.2,.4,.8):
    r=[]
    for nu,mu in ((40,0),(40,40)):
        s,ds,p0,p1,E=collide(a,a,nu,mu); h=lambda f:(np.diff(f,2)**2).sum()
        r.append(h(p1)/h(p0)-1)
    print(f"  a'={a}: opposing mean wave {r[0]:+.3e} ({r[0]/a**2:+.3f} a'^2); oscillating {r[1]:+.3e}")
# ---------- 4. hypotheses in the harmonic chart of an exact plane wave: beam width W, nu=V/W^2, Theta=W/V
print("4. weighted sup of first derivatives / (Theta a), harmonic chart, |x|<=W=0.3, d=1, a=0.5")
from scipy.integrate import solve_ivp
for V in (10,40,160):
    W=.3; a=.5; nu=V/W**2; Th=W/V
    u=np.linspace(0,1,int(200*nu)+1); 
    r=solve_ivp(lambda t,y:[y[1],a*nu*np.cos(nu*t)*y[0],y[3],-a*nu*np.cos(nu*t)*y[2]],[0,1],[1-a/nu,0,1+a/nu,0],t_eval=u,rtol=1e-9,atol=1e-11,max_step=.2/nu).y
    f,fp,h,hp=r; al=(fp/f+hp/h)/(f**-2+h**-2); D=lambda z:np.gradient(z,u,edge_order=2)
    al1=D(al); al2=D(al1)[5:-5]
    S={'d_u h_AB':abs(2*f*fp).max(),'d_u h_uA':Th*abs(al1).max()*W,'d_A h_uA':abs(al).max(),'d_u h_uu':Th**2*abs(al2).max()*W**2,'d_A h_uu':Th*abs(al1).max()*2*W}
    print(f"  V={V}: "+", ".join(f"{k} {v/a:.3f}" for k,v in S.items())+f"; mu=Th^2|h_uu|={Th**2*abs(al1).max()*W**2:.1e}")
