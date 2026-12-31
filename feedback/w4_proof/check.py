# 1. End-to-end numerical test of the theorem's identity: W4 = (1/2)int E^2 + K2^2/120 + int int d^2 (T0+rho T1+rho^2 T2), T_i in the manifestly nonnegative form.
# 2. Comparison of exact W2,W4 with full evolutions (review_scan/dn.py, read only).
import sys,numpy as np
from sympy import symbols,lambdify,integrate,expand,cancel,Rational,log,diff
sys.dont_write_bytecode=True
x,A,B,t,v=symbols('x a b t v',positive=True)
exact={'v':(1/24,37/17280),'v^2':(7/90,4073/729000),'v-v^2':((15-40+28)/360,(174825-850500+1602648-1378944+456176)/81648000)}
H={'v':t,'v^2':t**2,'v-v^2':t-t**2}
GL=np.polynomial.legendre.leggauss(60);gx=(GL[0]+1)/2;gw=GL[1]/2
def state(h):
    m=cancel(integrate(expand(h),(t,v,1))/(1-v));g=expand(cancel(((h.subs(t,v)-m)).subs(v,1-1/x))/x)
    I=lambda F:integrate(expand(F),x);D=lambda F:F.subs(x,B)-F.subs(x,A)
    G=I(g);J=G-G.subs(x,A);out={'g':g.subs(x,B),'J':J.subs(x,B),'E':D(I(g**2)),'e':-I(g**2).subs(x,B),'BJ':D(I(J)),'JJ':D(I(J**2)),'S0':D(I((x-A)**2*g**2)),'S1':D(I((x-A)*g**2))}
    return {k:lambdify((A,B),f,'numpy') for k,f in out.items()}
for name,h in H.items():
    import mpmath as mp
    st=state(h)
    # variables a=1/p, b=a/(q) ; p,q in (0,1)
    p,q=np.meshgrid(gx,gx,indexing='ij');w=np.outer(gw,gw);a=1/p;b=a/q;d=b-a;jac=a**2*a/q**2
    # high precision for small d: evaluate in mpmath-free way using longdouble where possible
    s={k:np.asarray(f(a.astype(np.longdouble),b.astype(np.longdouble)))*np.ones_like(a) for k,f in st.items()}
    U,bb,gg=s['J']/d,s['BJ']/d**2,s['g'];P=(s['E']-s['J']**2/d)/d;e=s['e']/d;m=s['JJ']/d**3;s0=s['S0']/d**3;s1=s['S1']/d**2;r=a/d;be=gg-U
    kap,X,y=1/60,1/30,1/60;al,eta,k,ep,dl=.58,.3,.625,.15,.47
    T0=P*(1-kap-X)*gg**2+X*P*e+e*(X*be**2+2*y*U*gg-kap*gg**2)+1.5*(s0-m-4/9*U*be)**2+(1/27-kap-y)*U**2*gg**2+U**4/54
    q4=al*U**2*be**2-eta*U**2*gg**2+k*bb**2*(2*U*gg-U**2)+6*dl*bb**4-4*dl*bb**3*U-2*ep*U**4+4*ep*U**3*gg
    qP=2*be**2+gg**2*(1)-al*U**2+2*al*U*gg+3*k*bb**2-2*(1+k)*U*bb
    qe=be**2-eta*U**2+2*eta*U*gg+3*k*bb**2-2*k*U*bb
    T1=P*qP+e*qe+2*s1*be**2+q4;T=T0+r*T1+2*r*r*P*be**2
    Ea=np.array([mp.quad(lambda z:mp.mpf(1),[0,0])]) if 0 else None
    Et=(s['E']+s['e'])[:,0];w2,w4=exact[name]
    I2=float((T*d*d*jac*w).sum());E2=float((Et**2*a[:,0]**2*gw).sum());K=float(((Et)*a[:,0]**2*gw).sum())
    print(name,'K2',K,w2,'| W4 exact %.10f  theorem side %.10f  = E^2/2: %.3e + K2^2/120: %.3e + int T: %.3e | min T>=0: %s | W4/K2^2 = %.4f'%(w4,E2/2+K*K/120+I2,E2/2,K*K/120,I2,bool((T>-1e-12*abs(T).max()).all()),w4/w2**2),flush=True)
sys.path.insert(0,'../review_scan')
from dn import run,grid
for N in (801,1601,3201):
    V=grid(1.,N)
    for name,f in (('v',lambda x:x),('v^2',lambda x:x*x)):
        w2,w4=exact[name];o=[]
        for s in (.8,.4):W=1-np.exp(-run(V,s*f(V))[2][-1]);o.append((W-s*s*w2)/s**4)
        print('evolution N',N,name,'(W-s^2W2)/s^4 at s=.8,.4: %.6f %.6f  extrapolated s->0: %.6f  exact W4 %.6f'%(o[0],o[1],(4*o[1]-o[0])/3,w4),flush=True)
