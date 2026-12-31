"""Self-similar class, own code. Unknowns (p, y=p w): p'=-p-p^2-2py-y^2/K, y'=-y/q+kap p-2py (prime = d/dl, l=-log t). zeta, theta from r=(-u)R(t), phi=Phi(t)-k log(-u), t=(-v)(-u)^-q.
Mode X=(-u)^-lam Y(t): d_u(Z X_v)+d_v(Z X_u)=0, Z=u^2G^2 => Y''+(2a+2-2lam)Y'-2 lam a Y=0, '=d/dxi, xi=l/(2q), a=G'/G."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def bg(K,p,w):          # y' gives w'=(y'-w p')/p = kap(1-w)+p w(w^2/K+2w-1), expanded to avoid 0/0
    q=1-K; y=p*w; dp=-p-p*p-2*p*y-y*y/K; dy=dp*w; dw=K/q*(1-w)+p*w*(w*w/K+2*w-1); k=K**.5; th=w/k; ze=(k-q*p*th)/(-q*p-1); s=ze+th; d=ze-th
    # s=(..): zeta+theta = [k(1+..)]: derivative numerically exact through closed forms
    dth=dw/k; num=k-q*p*th; den=-(q*p+1); dze=(-q*(dp*th+p*dth)*den+num*q*dp)/den**2
    return dp,dy,w,dw,ze,th,2*q*(p+(dze+dth)/s-(dze-dth)/d),s/d
def start(K,x):            # center series, fitted from the ODE: w=kap x/2+c2 x^2, p=1/x+p0+...
    q=1-K;kap=K/q; return 1/x-(2-K)/(2*q),kap*x/2+K*(4-3*K)/(12*q*q)*x*x
def orbit(K,L,extra=None,y0=(),x=1e-4,**kw):
    p,w=start(K,x); 
    def f(l,s): P=np.exp(s[0]);b=bg(K,P,s[1]); return [b[0]/P,b[3],P]+([] if extra is None else list(extra(l,s,b)))
    return solve_ivp(f,[-np.log(1-x),L],[np.log(p),w,np.log(x),*y0],method='DOP853',rtol=1e-12,atol=1e-15,**kw)
def g0(K,L=None):          # nu=0: g''+2a g'-2a g=0, plus integral of (G^2)' g0 dxi, G=R|s/d|
    q=1-K; L=L or min(max(45,30/min(K/q,1)),600)
    ex=lambda l,s,b:[s[4]/(2*q),(-2*b[6]*s[4]+2*b[6]*s[3])/(2*q),np.exp(2*s[2])*b[7]**2*2*b[6]*s[3]/(2*q)]
    S=orbit(K,L,ex,(1+1e-4/(2*q),1.,0.)); p,w,lR,g,gp,I=S.y; p=np.exp(p); b=bg(K,p,w); G=np.exp(lR)*abs(b[7]); return S.t/(2*q),g,gp,I,G,b[6]/p,w
def nz(v): return int((np.diff(np.sign(v))!=0).sum())
def fem(K,n=6000):         # quadratic form int G^2 f'^2+(G^2)' f^2 = E int G^2 f^2, P1 elements on graded mesh, Dirichlet at both ends
    from scipy.sparse import diags; from scipy.sparse.linalg import eigsh
    q=1-K; Xm=300.; xi=np.r_[np.geomspace(1e-3,6,n//2),np.linspace(6,Xm,n)[1:]]; mid=(xi[1:]+xi[:-1])/2; h=np.diff(xi)
    S=orbit(K,60,dense_output=True); l=np.minimum(mid*2*q,60); s=S.sol(l); b=bg(K,np.exp(s[0]),s[1]); G2=np.exp(2*s[2])*b[7]**2; a=np.where(mid*2*q<60,b[6],0); C=2*a*G2*h
    A=diags([(G2/h+C/3)[:-1]+(G2/h+C/3)[1:],(-G2/h+C/6)[1:-1],(-G2/h+C/6)[1:-1]],[0,1,-1]).tocsc(); M=diags([(G2*h/3)[:-1]+(G2*h/3)[1:],(G2*h/6)[1:-1],(G2*h/6)[1:-1]],[0,1,-1]).tocsc()
    e=eigsh(A,6,M,sigma=-1.05,which='LM',return_eigenvectors=False); e=np.sort(e); return 1+np.sqrt(-e[e<-2e-4])
if __name__=='__main__':
    print('K | zeros of g0 | g0\'(inf)G^2, integral of (G^2)\'g0 | min G\'/(G p), max w-1 | rates>1 from quadratic form (matrix)')
    for K in (.02,.1,.2,.3,1/3,.4,.45,.52,.53,.54,.55,.57613198,.69687900,.76558957,.80935102,.83951104,.85,.86,.92,.94):
        xi,g,gp,I,G,a,w=g0(K); print('%.5f | %d | %+.6e %+.6e | %+.1e %+.2e |'%(K,nz(g)+int(g[-1]*gp[-1]<0),gp[-1]*G[-1]**2,I[-1],a.min(),w.max()-1),np.round(fem(K),5),flush=True)
    f=lambda K:g0(K)[3][-1]; print('sign changes of the integral at K =',[round(brentq(f,*b,xtol=1e-9),7) for b in ((.52,.55),(.845,.86),(.925,.935))])
    # barrier: n on orbits, direct
    def nn(K,w,s): return 2*K**3*(1-w)+K*s*(K*K+6*K*w*w-4*K*w+2*w**3-w*w)-2*s*s*w*(K*K+2*K*w*w+w**3)
    m=[];mx=[]
    for K in np.r_[1e-3,np.linspace(.01,.33,33),1/3]: r=g0(K); m.append(r[5][np.exp(-2*(1-K)*r[0])>1e-9].min()); mx.append(r[6].max()-1)
    print('K<=1/3, 35 values: min G\'/(G p) = %.3e, max w-1 = %.2e'%(min(m),max(mx)))
    # n' on n=0 at positive root, grid, by differentiating along the flow
    K,w=np.meshgrid(np.linspace(.002,.998,500),np.linspace(.002,.998,500)); A=-2*w*(K*K+2*K*w*w+w**3);B=K*(K*K+6*K*w*w-4*K*w+2*w**3-w*w);C=2*K**3*(1-w); s=(-B-np.sqrt(B*B-4*A*C))/(2*A); p=s/(1-K)
    b=bg(K,p,w); d=nn(K,w+1e-30j*b[3],s+1e-30j*(1-K)*b[0]).imag/1e-30; print('n\' on positive root of n, 500x500 grid: min %.3e (all positive: %s), positive root everywhere %s'%(d.min(),(d>0).all(),(s>0).all()))
