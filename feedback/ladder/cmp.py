"""compare solutions with the exact transition: (a) on C, clock at a=1/3 side minimum; (b) in the interior along u=const at that time. No fitted parameter except the origin of q."""
import sys; from full import *; from scipy.interpolate import make_interp_spline; from scipy.optimize import brentq
np.set_printoptions(precision=5,suppress=True,linewidth=200); r3=np.sqrt(3)
def cone_fn(f):
    s,h,H=load(f+'.npz'); q=s.cone(h,H); t=s.t(H); T=np.concatenate([t+j*H for j in (-1,0,1,2)]); sg=[-1,1,-1,1]
    sp=lambda y,odd:make_interp_spline(T,np.concatenate([y*(g if odd else 1) for g in sg]),k=9)
    return s,h,H,q,sp(q['a'],0),sp(q['F'],1),sp(q['Th'],1)
def exact(t):  # q(t) on incoming ray, t=0 at q=0: t=q-log(cosh(2q/r3))/2 ; z
    f=lambda q:q-np.log(np.cosh(2*q/r3))/2-t; return np.tanh(2*brentq(f,-60,60)/r3)
if __name__=='__main__':
    for f in sys.argv[1:]:
        s,h,H,q,a,F,Th=cone_fn(f); 
        tt=np.linspace(0,H,4001); z=F(tt); i=np.where(np.sign(z[:-1])*np.sign(z[1:])<0)[0][0]; t0=brentq(F,tt[i],tt[i+1]); sg=np.sign(F(t0+.01)); # exact: F=0 at z=1/sqrt3
        te=(lambda qq:qq-np.log(np.cosh(2*qq/r3))/2)(r3/2*np.arctanh(1/r3)); d=np.linspace(-1.5,1.5,13); Z=np.array([exact(te+x) for x in d]); ae=(1+Z**2)/(3-Z**2); Fe=(Z-1/r3)/(1-Z/r3); Te=(Z+1/r3)/(1+Z/r3)
        print('==',f,'P %.7f'%(2*H),'P(1-a)-2log(2+sqrt3) = %.7f'%(q['P1a']-2*np.log(2+r3)),'1-a_max %.6f'%(1-a(tt).max()),'a_min-1/3 %.2e'%(a(tt).min()-1/3)); print(' t-t0  ',d); print(' a err ',a(t0+d)-ae); print(' F err ',sg*F(t0+d)-Fe); print(' Th err',sg*Th(t0+d)-Te)
        dd=np.linspace(-1.5,1.5,301); print('  effective k=tanh(P(1-a)/4)=%.6f (1/sqrt3=%.6f)'%(np.tanh(q['P1a']/4),1/r3),' sup|t|<1.5 of a err %.2e'%abs(a(t0+dd)-np.array([(lambda z:(1+z*z)/(3-z*z))(exact(te+x)) for x in dd])).max())
        # (b) interior at t0 : Theta(x) from Theta(1), d Theta/dlog x=(1-T^2)(r3-T)
        i=np.argmin(abs(s.t(H)-t0%H)); th=q['th'][i]*np.sign(q['F'][(i+3)%s.nt]) ; mu=q['mu'][i]; xs=np.array([.9,.7,.5,.4,.3,.2,.1,.05,.02]); E=s.ev(xs); from scipy.integrate import solve_ivp
        T1=(q['Th'][i])*(1 if abs(q['Th'][i])>0 else 1); sgn=np.sign(T1) if True else 1
        zc=lambda T:(T-1/r3)/(1-T/r3); best=None
        for g in (1,-1):
            S=solve_ivp(lambda y,T:(1-T**2)*(r3-T),[0,np.log(xs[-1])],[g*T1],t_eval=np.log(xs),rtol=1e-10,atol=1e-12).y[0]; e=abs(g*(E@q['th'][i])-S)[:3].max(); best=min([best,(e,g,S)],key=lambda b:b[0]) if best else (e,g,S)
        e,g,S=best; print('  x     ',xs); print('  theta ',g*(E@q['th'][i])); print('  exact ',S); print('  mu    ',E@mu); print('  exact ',(1+zc(S)**2)/4)
