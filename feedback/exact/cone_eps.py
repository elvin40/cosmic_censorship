"""g_eps (family with c=0): past cone N of O by exact separation; outgoing expansion of invariant sections; search for a section with theta_L>0 everywhere; shear on N.
N: homothetic images of one ray tau -> (eta,rho,z): eta'^2=1+eta^6, rho'^2=1-eps^2 rho^6, z'=eta^6+eps^2 rho^6."""
import numpy as np, sympy as sp, sys
from scipy.integrate import solve_ivp
from scipy.optimize import minimize, linprog
n,p,f,z,e=sp.symbols('n p f z e',positive=True); X=[n,p,f,z]
G=n**4+e**2*p**4; H=n**2+e**2*p**2; A=e*p**2*n**2*(p**2-n**2)/H
g=sp.zeros(4,4); g[0,0]=-G; g[1,1]=G; g[3,3]=H/G; g[2,3]=g[3,2]=H/G*A; g[2,2]=sp.cancel(H/G*A**2+p**2*n**2*G/H)
dg=[[[sp.diff(g[a,b],c) for c in X] for b in range(4)] for a in range(4)]
Gf=sp.lambdify((n,p,e),g,'numpy'); dGf=sp.lambdify((n,p,e),[[[dg[a][b][c] for c in range(4)] for b in range(4)] for a in range(4)],'numpy')
def ray(ep,T):
    F=lambda t,y:[y[1],3*y[0]**5,y[3],-3*ep**2*y[2]**5,y[0]**6+ep**2*y[2]**6]
    return solve_ivp(F,[0,T[-1]],[0,1,0,1,0],t_eval=T,rtol=1e-12,atol=1e-14,method='DOP853').y
def setup(ep,N=160,xmax=30):
    # tau grid from eta grid
    y=ray(ep,np.linspace(0,1.4,2001)); from scipy.interpolate import PchipInterpolator as PI
    eta=np.concatenate([np.linspace(.05,3,N//2),np.geomspace(3.05,xmax,N//2)])
    from scipy.integrate import quad
    T=np.array([quad(lambda w:1/np.sqrt(1+w**6),0,q,epsabs=1e-13,epsrel=1e-13)[0] for q in eta])
    return T,ray(ep,T)
def basis(y,ep,m):
    """h=sum a_k Z^k, Z=1-(rho/eta)^2: smooth on the sphere N/K at the pole (Z=1) and at the equator (Z~z^2)"""
    n,n1,p,p1,z=y; n2=3*n**5; z1=n**6+ep**2*p**6; z2=6*n**5*n1+6*ep**2*p**5*p1
    p2=-3*ep**2*p**5; q=p/n; q1=p1/n-p*n1/n**2; q2=p2/n-2*p1*n1/n**2-p*n2/n**2+2*p*n1**2/n**3
    Z=1-q*q; Z1=-2*q*q1; Z2=-2*q1*q1-2*q*q2; B=[];
    for k in range(1,m+1):
        a=Z**k; b=k*Z**(k-1)*Z1; c=k*Z**(k-1)*Z2+(k*(k-1)*Z**(k-2)*Z1**2 if k>1 else 0); B.append((a,b,c))
    return np.array(B) # m,3,N
def theta(ep,y,h,h1,h2):
    n,n1,p,p1,z=y; n2=3*n**5; p2=-3*ep**2*p**5; z1=n**6+ep**2*p**6; z2=6*n**5*n1+6*ep**2*p**5*p1
    # mu=e^h/n
    l=h-np.log(n); l1=h1-n1/n; l2=h2-n2/n+n1**2/n**2; mu=np.exp(l)
    def sc(w,q,q1,q2): M=mu**w; return M*q, M*(q1+w*l1*q), M*(q2+2*w*l1*q1+(w*l2+w*w*l1**2)*q)
    a=sc(1,n,n1,n2); b=sc(1,p,p1,p2); c=sc(4,z,z1,z2); out=[]
    for i in range(len(n)):
        E,R=a[0][i],b[0][i]; g=np.array(Gf(E,R,ep),float); D=np.array(dGf(E,R,ep),float)
        Gam=.5*(D+D.transpose(0,2,1)-D.transpose(1,2,0).transpose(0,1,2)) if 0 else .5*(np.einsum('abc->abc',D)+np.einsum('acb->abc',D)-np.einsum('bca->abc',D))
        e1=np.array([a[1][i],b[1][i],0,c[1][i]]); e2=np.array([0,0,1.,0]); de=np.array([a[2][i],b[2][i],0,c[2][i]])
        hh=np.array([[e1@g@e1,e1@g@e2],[e1@g@e2,e2@g@e2]]); hi=np.linalg.inv(hh)
        # generator (future: eta decreasing): ray tangent -(eta',rho',phi',z') at scale mu ; phi'=eps(eta^2-rho^2), check null
        m=mu[i]; k=-np.array([m*n1[i],m*p1[i],ep*(n[i]**2-p[i]**2),m**4*z1[i]])
        kn=k@g@k/(g[0,0]*k[0]**2); al=-1/(3*l1[i])*0+1/(3*(n1[i]/n[i]-h1[i])); Lb=k*al   # Lb log(scale)=-1
        # L: null normal, g(L,Lb)=-2. take T=-d_eta direction, remove tangential parts
        T=np.array([-1.,0,0,0]); 
        c1=np.array([T@g@e1,T@g@e2]); w=T-(hi@c1)[0]*e1-(hi@c1)[1]*e2
        # w in normal plane = x Lb + y L ; w.w=-4xy... ; w.Lb=-2y
        yy=-(w@g@Lb)/2; xx=-(w@g@w)/(4*yy) ; L=(w-xx*Lb)/yy
        Kab=lambda u,v,du:du@g@L+np.einsum('abc,a,b,c',Gam,L,u,v)
        th=-(hi[0,0]*Kab(e1,e1,de)+2*hi[0,1]*Kab(e1,e2,0*de)+hi[1,1]*Kab(e2,e2,0*de))
        K1=lambda V,u,v,du:-(du@g@V+np.einsum('abc,a,b,c',Gam,V,u,v))
        cb=np.array([[K1(Lb,e1,e1,de),K1(Lb,e1,e2,0*de)],[K1(Lb,e1,e2,0*de),K1(Lb,e2,e2,0*de)]]); M=hi@cb; tr=np.trace(M); s2=np.trace(M@M)-tr*tr/2
        out.append((th,tr,s2,kn,abs(Lb@g@e1)+abs(Lb@g@e2)+abs(L@g@L),np.sqrt(np.linalg.det(hh)),e1@g@e1))
    return np.array(out).T
def best(ep,m=6,N=60,xmax=12,verbose=0):
    T,y=setup(ep,N,xmax); B=basis(y,ep,m)
    F=lambda a:theta(ep,y,*np.einsum('k,kjn->jn',a[:m],B))[0]
    a=np.zeros(m); t=F(a).min(); hist=[t]; d=.3
    for it in range(60):  # sequential LP: max t with trust region
        f0=F(a); J=np.array([(F(a+1e-5*np.eye(m)[k])-f0)/1e-5 for k in range(m)]).T
        r=linprog(np.r_[np.zeros(m),-1],A_ub=np.c_[-J,np.ones(len(f0))],b_ub=f0,bounds=[(-d,d)]*m+[(None,None)])
        if r.status: d/=2; continue
        an=a+r.x[:m]; tn=F(an).min()
        if tn>f0.min()+1e-7: a=an; d=min(d*1.5,1)
        else: d/=3
        if d<1e-6: break
    return F(a).min(),F(np.zeros(m)).min(),a
if __name__=='__main__':
    T,y=setup(0.,40); o=theta(0.,y,0*T,0*T,0*T); print('Kasner control: null',abs(o[3]).max(),'normal',o[4].max(),'theta_L pole/equator',o[0][-1],o[0][0])
    for ep in [float(q) for q in sys.argv[1:]] or [0,.1,.3,.6,1,1.5,2,3,4,5]:
        T,y=setup(ep,80); o=theta(ep,y,0*T,0*T,0*T); q=o[2]/2/ (o[1]/2)**2  # shear relative
        t,t0,a=best(ep); print(f'eps={ep}: null {abs(o[3]).max():.1e} min theta (eta=const) {o[0].min():.4f} max {o[0].max():.4f}; best min theta_L over sections {t:.4f}  coeffs {np.round(a,3)}; rho/eta at pole side {y[2][-1]:.3f}',flush=True)
