"""Independent 4-dimensional check.  Metric typed from dsigma+B, B=-S J x (curl B=-4S), W=J grad S, D=r^2+S^2, F=r+eps S:
 g=(dr+W)(dsigma+B)+(F/D)(dsigma+B)^2+D|dx|^2.   (1) Ricci=0 at rational points (exact); (2) null expansions of (r,sigma)=(R(x),H(x)) from
the mean curvature vector, future normals fixed by k(d center time)<0; (3) Kasner cylinders/HIDDEN sphere at c=0; (4) comparison with Er,Q."""
import sympy as sp, numpy as np
from lib import *; from midell import *; from hom import setup
r,x,y,s,e,c=sp.symbols('r x y s e c',real=True); V=(r,x,y,s)
S=(e+c)*x**2+(e-c)*y**2; D=r**2+S**2; F=r+e*S; w=sp.Matrix([1,-sp.diff(S,y),sp.diff(S,x),0]); b=sp.Matrix([0,S*y,-S*x,1])
g=(w*b.T+b*w.T)/2+F/D*b*b.T+sp.diag(0,D,D,0)
def ricci(pt,ev):
    sub={e:ev[0],c:ev[1]}; G=g.subs(sub); pd=dict(zip(V[:3],pt)); dg=[G.diff(v) for v in V]; gi=G.subs(pd).inv(); d1=[m.subs(pd) for m in dg]; d2=[[m.diff(v).subs(pd) for v in V] for m in dg]
    # Christoffel and derivative at the point, exact rationals
    low=lambda d:[[[ (d[k][m,j]+d[j][m,k]-d[m][j,k])/2 for k in range(4)] for j in range(4)] for m in range(4)]
    G0=low(d1); Ga=[[[sum(gi[a,m]*G0[m][j][k] for m in range(4)) for k in range(4)] for j in range(4)] for a in range(4)]
    dGa=[]
    for l in range(4):
        L1=low([d2[k][l] for k in range(4)]); dgi=-gi*d1[l]*gi; dGa.append([[[sum(gi[a,m]*L1[m][j][k]+dgi[a,m]*G0[m][j][k] for m in range(4)) for k in range(4)] for j in range(4)] for a in range(4)])
    R=range(4); return [sp.nsimplify(sum(dGa[a][a][j][k]-dGa[k][a][j][a] for a in R)+sum(Ga[a][a][m]*Ga[m][j][k]-Ga[a][k][m]*Ga[m][j][a] for a in R for m in R)) for j in R for k in R]
Q_=sp.Rational
gf=sp.lambdify((r,x,y,e,c),[g]+[g.diff(v) for v in V],'numpy')
def theta(ev,emb,p,h=2e-4):
    """emb(x,y)->(r,x,y,s). returns theta along the two future unit-energy null normals (T+n,T-n), n pointing to larger |x|/graph side, 4th-order differences"""
    f=lambda i,j:np.array(emb(p[0]+i*h,p[1]+j*h),float); P0=f(0,0); w1={-2:1/12,-1:-2/3,1:2/3,2:-1/12}; w2={-2:-1/12,-1:4/3,0:-5/2,1:4/3,2:-1/12}
    t=[sum(v*f(i,0) for i,v in w1.items())/h,sum(v*f(0,i) for i,v in w1.items())/h]; tt=[[sum(v*f(i,0) for i,v in w2.items())/h**2,sum(v*u*f(i,j) for i,v in w1.items() for j,u in w1.items())/h**2],[0,sum(v*f(0,i) for i,v in w2.items())/h**2]]; tt[1][0]=tt[0][1]
    G,*dG=[np.array(m,float) for m in gf(P0[0],P0[1],P0[2],*ev)]; Gi=np.linalg.inv(G); dG=np.array(dG); Ga=.5*np.einsum('am,mjk->ajk',Gi,np.einsum('kmj->mjk',dG)+np.einsum('jmk->mjk',dG)-dG)
    q=np.array([[t[i]@G@t[j] for j in (0,1)] for i in (0,1)]); qi=np.linalg.inv(q); H=sum(qi[i,j]*(tt[i][j]+np.einsum('ajk,j,k->a',Ga,t[i],t[j])) for i in (0,1) for j in (0,1))
    pr=lambda v:v-sum(qi[i,j]*(t[j]@G@v)*t[i] for i in (0,1) for j in (0,1))
    T=pr(np.array([-1.,0,0,0])); T2=T@G@T; assert T2<0; T/=np.sqrt(-T2); n=pr(np.array([0,0,0,1.])); n+=(n@G@T)*T; n/=np.sqrt(n@G@n); assert np.linalg.eigvalsh(q).min()>0
    return -(H@G@(T+n)),-(H@G@(T-n)),H@G@H,q
if __name__=='__main__':
    for pt,ev in [((1,Q_(1,2),Q_(1,3)),(2,Q_(1,2))),((Q_(2,3),1,Q_(-1,2)),(Q_(1,3),Q_(1,5)))]: print('Ricci',set(ricci(pt,ev)))
    # orientation: at the center x=0, sigma=-r^2/4, K=(2r,x,y,4sigma)/3 is timelike and points to larger r; the future is -K, dr<0, so -d_r^perp is future (it is null-limit causal: g_rr=0)
    # HIDDEN sphere at c=0, r=1: sin al=rho/R, dz/drho=-tan(al) sqrt(G g_phiphi)/W ; here sqrt(...)=sqrt(D/F * 1)... taken from the metric: unit z-length sqrt(gzz-gzphi^2/gphiphi)
    for ev in (0.,.3,1.,3.):
        for Rr in (3.,6.):
            def slope(rho):
                G=np.array(gf(1.,rho,0.,ev,0.)[0],float); gz=G[3,3]-G[3,2]**2/G[2,2]; return -np.sqrt(G[1,1]/gz)*(rho/Rr)/np.sqrt(1-(rho/Rr)**2)
            from scipy.integrate import quad
            for rho in (.5,1.5,2.5):
                emb=lambda a,b_:(1.,a,b_,quad(slope,rho,np.hypot(a,b_),epsabs=1e-13)[0]); t1,t2,_,_=theta((ev,0.),emb,(rho,0.)); G=np.array(gf(1.,rho,0.,ev,0.)[0],float); f=np.sqrt(G[1,1]); q=rho/Rr; Dd=1+3/(1+ev**2*rho**6)
                a,b_=t1*t2*f*f,(q*q+(1-q*q)*Dd)**2-4/Rr**2; print('HIDDEN eps',ev,'R',Rr,'rho',rho,'theta',round(t1*f,5),round(t2*f,5),'product',round(a,5),'formula',round(b_,5),'rel. diff %.1e'%abs(a/b_-1))
    rng=np.random.default_rng(3); bad=0; n=0
    for _ in range(300):
        ev=rng.uniform(0,3); k=rng.uniform(max(.05,np.sqrt(max(0,(1-4*ev*ev)/2))+.02),.98); mid=int(rng.integers(2)); q=np.sqrt(1-k*k) if mid else k; c0,A0,_=setup(ev,k); A=Aex(ev,c0,k*k) if mid else A0; C,HD=HDof(ev,c0,A)
        Y=Yell(C); wv=info(1,ev,q,mid)[4]; h4=rng.normal()*2; h2=rng.normal(); Qm=Qell(C); r0=rng.uniform(.1,1)
        emb=lambda a,b_:(r0+A[0,0]*a*a+2*A[0,1]*a*b_+A[1,1]*b_*b_,a,b_,r0*h2*(Qm[0,0]*a*a+2*Qm[0,1]*a*b_+Qm[1,1]*b_*b_)/wv+np.dot(HD+h4*Y/wv**2,[a**4,a**3*b_,a*a*b_*b_,a*b_**3,b_**4]))
        rho=np.sqrt(1-r0); ph=rng.uniform(0,3); t1,t2,HH,_=theta((ev,c0),emb,(rho*np.cos(ph),rho*np.sin(ph))); o=fG(1,ev,q,mid,[1,h4],0,[h2,0,0],rho**2,ph)[0]
        both=t1<0 and t2<0; crit=o[0]>0 and o[1]>0; n+=1; bad+=(both!=crit) and min(abs(t1),abs(t2))>1e-6
    print('random surfaces',n,'disagreements between (theta_1<0 and theta_2<0) and (Er>0 and Q>0):',bad)
