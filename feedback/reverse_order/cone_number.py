"""One-ray number B(b)=sup_{x<b} x*int_x^b V ds (UNCERTAINTY Theorem 1) on the outgoing cone u=-1 of exactly self-similar solutions.
Hedgehog n=0 (stable, N=0), coupling al: Bondi form, y=r/(-u), F''*y(2y-gb)=F'(gb+g(1-2al sin^2F)-4y)-g sin2F/y, g'=al y F'^2 g, (y gb)'=g(1-2al sin^2F),
affine ds=g dy, V=al (F'/g)^2. Expansion 1/g>0. 2m/r=1-gb/g (gb=e^{2nu} normalised: g^{-1}gb=1-2m/r).
Kasner (-1,2,2)/3, generator in the plane of the equal exponents: exact Jacobi fields."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
def rhs(y,Y,al):
    F,p,lg,gb=Y; g=np.exp(lg); s=np.sin(F)**2; q=g*(1-2*al*s)
    return [p,(p*(gb+q-4*y)-g*np.sin(2*F)/y)/(y*(2*y-gb)),al*y*p*p,(q-gb)/y]
def fromC(yc,p,al,sgn,h=1e-3):
    # at C: F=pi/2, gb=2y, g(1-2al)=2y; F'' at C from the differentiated equation, then a second-order start
    lg=np.log(2*yc/(1-2*al)); g=np.exp(lg)
    # N=p(gb+q-4y)-g sin2F/y ; N'=F''*0+p(gb'+q'-4)+2 g p/y ; D'=y(2-gb'), gb'=0, q'=g'(1-2al)=al y p^2 *2y
    gp=al*yc*p*p; qp=2*yc*gp
    F2=(p*(qp-4)+2*g*p/yc)/(yc*2)      # N'=F2*D'
    lg2=al*(p*p+2*yc*p*F2); gb2=qp/yc
    d=sgn*h*yc
    return yc+d,[np.pi/2+p*d+F2*d*d/2,p+F2*d,lg+gp*d+lg2*d*d/2,2*yc+gb2*d*d/2]
def interior(al,x0,h):
    yc,p,a,lgc=x0
    y0=1e-4; b=a      # retarded time: F(t,r)=a r/(-t)+.. with -t=1-r -> a y(1+y)
    Y0=[a*y0*(1+y0),a*(1+2*y0),lgc,np.exp(lgc)]
    ym=.6*yc
    A=solve_ivp(rhs,[y0,ym],Y0,args=(al,),rtol=1e-11,atol=1e-13,method='DOP853').y[:,-1]
    y1,Y1=fromC(yc,p,al,-1,h); B=solve_ivp(rhs,[y1,ym],Y1,args=(al,),rtol=1e-11,atol=1e-13,method='DOP853').y[:,-1]
    return A-B
def solve(al,x,h):
    return least_squares(lambda z:interior(al,z,h),x,xtol=1e-14,ftol=1e-14,gtol=1e-14)
def cone(al,x,h,ymax=1e6):
    yc,p,a,lgc=x; y0=1e-4
    y1,Y1=fromC(yc,p,al,-1,h); y2,Y2=fromC(yc,p,al,1,h)
    L=solve_ivp(rhs,[y1,y0],Y1,args=(al,),rtol=1e-11,atol=1e-13,method='DOP853',dense_output=True)
    ev=lambda y,Y,al:Y[3]*np.exp(-Y[2])-1e-6; ev.terminal=True
    R=solve_ivp(rhs,[y2,ymax],Y2,args=(al,),rtol=1e-11,atol=1e-13,method='DOP853',dense_output=True,events=ev)
    trapped=len(R.t_events[0])>0; ye=R.t[-1]*(1-1e-9)
    y=np.concatenate([np.geomspace(y0,y1,4000),np.geomspace(y2,ye,40000)])
    Y=np.hstack([L.sol(y[y<=y1]),R.sol(y[y>=y2])]); g=np.exp(Y[2]); p=Y[1]
    f=al*p*p/g      # V ds
    G=lambda q:np.concatenate([[0],np.cumsum((q[1:]+q[:-1])/2*np.diff(y))])
    s=y0*g[0]+G(g); I=G(f); B=np.array([np.max(s[:k]*(I[k-1]-I[:k])) for k in range(200,len(y),200)])
    assert np.all(np.diff(B)>=-1e-12)   # monotone in b/|u|
    return trapped,ye,B,y[200:len(y):200],1-Y[3]/g
if __name__=='__main__':
    for h in (2e-3,1e-3):
        x=np.array([.5,4.,2.,0.]); print('h',h)
        for al in (0.,.01,.03,.05,.06,.0655,.068,.0688,.0688413,.0725,.1,.15):
            r=solve(al,x,h); x=r.x; t,ye,B,yb,mu=cone(al,x,h)
            i=np.searchsorted(yb,x[0]); 
            print(f'al={al:.7f} res={np.abs(r.fun).max():.1e} yC={x[0]:.6f} 2m/r on C={np.interp(x[0],np.r_[yb],mu[200::200][:len(yb)]):.5f} (2al={2*al:.5f})',
                  'trapped' if t else 'untrapped to r=1e6',f'y_end={ye:.4g} B(C)={B[i]:.4f} B(end)={B[-1]:.4f} 2m/r_end={mu[-1]:.4f}',flush=True)
    # Kasner: D^2=(t^{-1/3}*3/7(1-t^{7/3}))*(3t^{2/3}(1-t^{1/3})), s=3/5(1-t^{5/3}), V=-D''/D
    import sympy as sp
    t=sp.symbols('t',positive=True); D=sp.sqrt(sp.Rational(9,7)*t**sp.Rational(1,3)*(1-t**sp.Rational(7,3))*(1-t**sp.Rational(1,3)))
    E=t**sp.Rational(-2,3); ds=lambda f:-E*sp.diff(f,t); V=sp.simplify(-ds(ds(D))/D)
    Vf=sp.lambdify(t,V); Dp=sp.lambdify(t,ds(D))
    T=1-np.geomspace(1e-3,1-1e-6,200001); T=T[T>0]; s=.6*(1-T**(5/3)); v=Vf(T); I=np.concatenate([[0],np.cumsum((v[1:]+v[:-1])/2*np.diff(s))])
    for tb in (.5,.1,.05,.03,.02,.01,1e-3,1e-4):
        k=np.argmin(abs(T-tb)); print('Kasner t_b/t_0',tb,'B',round(float(np.max(s[:k]*(I[k]-I[:k]))),4),"D'",round(float(Dp(T[k])),4))
