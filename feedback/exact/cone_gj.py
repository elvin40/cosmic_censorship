"""Polarized family g_j: past cone as graph z=v^q F(y), y=u/v: F'(qF-yF')=C(1+y^j)^b, F(0)=0; theta_L of invariant sections v=e^h, h poly in Z=4y/(1+y)^2.
Independent of cone_eps.py except for the optimizer. j=1 is Kasner."""
import numpy as np, warnings; warnings.filterwarnings('ignore')
from scipy.integrate import solve_ivp
from scipy.optimize import linprog
def fam(j):
    a=-np.sqrt(2-1/j); c0=j**2*2**(2/j); q=1+j*(2*a*a-4*a)/2; b=2*a*a-4*a
    S=lambda u,v:u**j+v**j
    def met(u,v): s=S(u,v); W=v**(2*j)-u**(2*j); return np.array([-c0/2*s**(2*a*a-2*a),s**(-2*a)*W**2,s**(2*a)])  # guv, gpp, gzz
    return a,c0,q,b,met
def cone(j,N=60,p1=.985):
    a,c0,q,b,met=fam(j); C=c0/4                      # null: g^{uv}2 fu fv + g^{zz}=0 -> fu fv = c0/4 S^b
    # p=sqrt y, F=p*G: solve F' from quadratic: y F'^2 - q F F' + C(1+y^j)^b=0, branch regular at 0
    def Fy(y,F): R=C*(1+y**j)**b; d=q*q*F*F-4*y*R; return 2*R/(q*F+np.sqrt(max(d,0)))
    p0=1e-3; F0=np.sqrt(2*C/(q-.5))*p0 if 0 else None
    # near 0: F=A p, F'=A/(2p): (A/2p)(qA p - A p/2)=C -> A^2 (q-1/2)/2=C
    A=np.sqrt(2*C/(q-.5)); s=solve_ivp(lambda p,F:[2*p*Fy(p*p,F[0])],[p0,.9999],[A*p0],dense_output=True,rtol=1e-12,atol=1e-14,method='DOP853')
    p=np.linspace(.03,p1,N); return p,s,(lambda P:s.sol(P)[0]),Fy
def theta(j,p,Ff,Fy,h,h1,h2):
    a,c0,q,b,met=fam(j); out=[]
    for i,P in enumerate(p):
        y=P*P; F=Ff(P); Fp=2*P*Fy(y,F); d=1e-4; Fpp=(2*(P+d)*Fy((P+d)**2,Ff(P+d))-2*(P-d)*Fy((P-d)**2,Ff(P-d)))/2/d
        # curve: v=e^h, u=v p^2, z=v^q F ; derivatives in p at h=0 (scale invariance)
        H1,H2=h1[i],h2[i]; v1=H1; v2=H2+H1**2; X0=np.array([y,1.,0,F]); 
        X1=np.array([v1*y+2*P,v1,0,q*H1*F+Fp]); X2=np.array([v2*y+4*P*v1+2,v2,0,(q*H2+q*q*H1**2)*F+2*q*H1*Fp+Fpp])
        def G(u,v): m=met(u,v); g=np.zeros((4,4)); g[0,1]=g[1,0]=m[0]; g[2,2]=m[1]; g[3,3]=m[2]; return g
        g=G(y,1.); e=1e-5; D=np.zeros((4,4,4)); D[:,:,0]=(G(y+e,1)-G(y-e,1))/2/e; D[:,:,1]=(G(y,1+e)-G(y,1-e))/2/e
        Gam=.5*(D+D.transpose(0,2,1)-np.einsum('bca->abc',D))
        fu=Fy(y,F); fv=q*F-y*fu; cov=np.array([-fu,-fv,0,1.]); k=np.linalg.inv(g)@cov
        if k[1]>0: k=-k          # future: u,v decrease
        e2=np.array([0,0,1.,0]); g11=X1@g@X1; g22=g[2,2]
        T=np.array([-1.,-1.,0,0]); w=T-(T@g@X1)/g11*X1
        # normalise k: k(log scale)=-1 along generators, scale fn log v - h(p); p=sqrt(u/v)
        dls=k[1]-H1*(k[0]-y*k[1])/(2*P); Lb=k/abs(dls); yy=-(w@g@Lb)/2; xx=-(w@g@w)/(4*yy); L=(w-xx*Lb)/yy
        II=lambda V,A,B,dd:-(dd@g@V+np.einsum('abc,a,b,c',Gam,V,A,B))
        th=II(L,X1,X1,X2)/g11+II(L,e2,e2,0*X2)/g22; out.append((th,k@g@k/(g[0,1]*k[0]*k[1]),dls,abs(k@g@X1),g11,II(Lb,X1,X1,X2)/g11,II(Lb,e2,e2,0*X2)/g22))
    return np.array(out).T
def basis(p,m):
    y=p*p; Z=lambda p:4*p*p/(1+p*p)**2; d=1e-4; T=[]
    for k in range(1,m+1):
        f=lambda P:np.cos(k*np.arccos(np.clip(2*Z(P)-1,-1,1))); T.append((f(p),(f(p+d)-f(p-d))/2/d,(f(p+d)+f(p-d)-2*f(p))/d**2))
    return np.array(T)
if __name__=='__main__':
    for j in (1,2,3,4,6):
        p,s,Ff,Fy=cone(j); 
        for m in (3,5,7):
            B=basis(p,m); f=lambda a:theta(j,p,Ff,Fy,*np.einsum('k,kjn->jn',a,B)); a=np.zeros(m); d=.1; f0=f(a); base=f0[0].min(),f0[0].max(); o=f0
            for it in range(60):
                J=np.array([(f(a+1e-5*np.eye(m)[k])[0]-o[0])/1e-5 for k in range(m)]).T
                r=linprog(np.r_[np.zeros(m),-1],A_ub=np.c_[-J,np.ones(len(p))],b_ub=o[0],bounds=[(-d,d)]*m+[(None,None)])
                n=f(a+r.x[:m])
                if np.isfinite(n).all() and n[0].min()>o[0].min()+1e-7 and (n[2]<0).all(): a=a+r.x[:m]; o=n; d=min(1.5*d,1)
                else: d/=3
                if d<1e-6: break
            print(f'j={j} m={m}: v=const section theta in [{base[0]:.3f},{base[1]:.3f}], optimized min {o[0].min():.4f} max {o[0].max():.4f}; null {abs(o[1]).max():.1e} normal {o[3].max():.1e} transversal {(o[2]<0).all()} spacelike {(o[4]>0).all()}',flush=True)
