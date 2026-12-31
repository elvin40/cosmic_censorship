# check of (5.4): gbar1 * 2K2(f, X0[f]) = -E_f(1+int z) + int z*Qf dd for a field f that differs from the background field h; X0[f]=(B-x)f_x+B_x theta_f
import numpy as np
from zform import cum
from chk_quartic import ing
def pre(fun,t,n,a): # f=sum a cos(n pi v): gamma exactly
    v=t/(1+t);x=1+t;h=np.cos(np.pi*np.outer(v,n))@a;m=-(np.sin(np.pi*np.outer(v,n))/(np.pi*n))@a*x;return (h-m)/x
rng=np.random.default_rng(1);n=np.arange(1,6);t=np.concatenate([[0],np.geomspace(1e-6,1e6,20001)]);T=np.trapezoid
for k in range(4):
    a=.6*rng.standard_normal(5);b=rng.standard_normal(5);q=ing(t,pre(None,t,n,a));f=ing(t,pre(None,t,n,b));i=q['i']
    g=np.exp(cum(q['Pp']*(1+i),t));Q=cum(g*q['Pp'],t);z=Q*i*i;gb=g[-1]-Q[-1];d=t
    Qf=d*f['Pp']*(1+d)**2+f['P']+2*f['S1']+f['S2']-2*f['U']*f['B']-f['N'];rhs=-f['E']*(1+T(z,t))+T(z*Qf,t)
    rhs2=-f['E']*(1+T(z,t))+T(z*(d*f['Pp']*(1+2*d)+f['P']+2*f['S1']-2*f['U']*f['B']),t)+T(Q*(d*pre(None,t,n,b)**2+f['S2']*i*i),t)+T(g*q['Pp']*(f['J']**2-f['N']*i),t)
    # direct quadrature on v
    N=40001;v=np.linspace(0,1,N);h=np.cos(np.pi*np.outer(v,n))@a;iv=np.where(v>0,1/np.where(v>0,v,1),0)
    ph=np.where(v>0,(np.sin(np.pi*np.outer(v,n))/(np.pi*n))@a*iv,h[0]);th=h-ph;A=cum(th**2*iv,v);G=np.exp(A);I=cum(G*th**2,v);gbar=np.trapezoid(G,v);Bx=I*iv**2/gbar;B=1-(cum(Bx,v)[-1]-cum(Bx,v))
    F=np.cos(np.pi*np.outer(v,n))@b;Fx=-(np.sin(np.pi*np.outer(v,n))*(np.pi*n))@b;pf=np.where(v>0,(np.sin(np.pi*np.outer(v,n))/(np.pi*n))@b*iv,F[0]);Y=(B-v)*Fx+Bx*(F-pf)
    tail=lambda u:(lambda c:c[-1]-c)(cum(u,v));om=np.maximum(1-v,1e-300);cov=tail(F*Y)-tail(F)*tail(Y)/om;w=v<1-2e-3
    D=2*T((cov/om**2)[w],v[w]);print('formula %.6f  by parts %.6f  direct %.6f'%(rhs/gb,rhs2/gb,D),' gbar',gb,gbar)
