"""Twist response on Kasner. g_eps (eps=0: Kasner (-1,2,2)/3; eps: twist about the axis). O at eta=0, center rho=z=0, proper time to O: eta^3/3 for every eps.
S = (future cone of o=(eta0)) cap (past cone of p=(eta1)) on the center. Area A(S) against pi*tau^2 (flat). Matter that adds blueshift gives A larger at given tau.
Exact cones (separable): int_eta^eta0 deta/sqrt(1+k^2 eta^6)=int_0^rho drho/sqrt(1-k^2 e^2 rho^6), z=int k eta^6/sqrt+int k e^2 rho^6/sqrt."""
import numpy as np
from scipy.optimize import brentq,fsolve
x_,w_=np.polynomial.legendre.leggauss(40);x_=(x_+1)/2;w_=w_/2
def I(f,a,b): t=a+(b-a)*x_;return (b-a)*(w_*f(t)).sum()
def rho_of(U,k,e):                      # invert int_0^rho = U
    if k*e==0: return U
    r=U
    for _ in range(60):
        d=(I(lambda r:1/np.sqrt(1-(k*e)**2*r**6),0,r)-U)*np.sqrt(1-(k*e)**2*r**6);r-=d
        if abs(d)<1e-15*abs(U)+1e-300: break
    return r
def cone(ev,eta,k,e):
    """k=tan-type parameter; use c=cos,s=sin of polar angle to include the poles: p_rho=s, k_z=c/ev^3"""
    s,c=np.sin(k),np.cos(k)/abs(ev)**3;f=lambda h:1/np.sqrt(s*s+c*c*h**6);U=abs(I(f,eta,ev))*s
    # rho: int drho/sqrt(s^2-c^2e^2rho^6)=int deta/sqrt
    V=abs(I(f,eta,ev));r=rho_of2(V,s,c,e);z=abs(I(lambda h:c*h**6*f(h),eta,ev))*np.sign(1)+I(lambda q:c*e*e*q**6/np.sqrt(s*s-(c*e)**2*q**6),0,r);return r,z
def rho_of2(V,s,c,e):
    r=V*s
    for _ in range(80):
        g=np.sqrt(s*s-(c*e)**2*r**6);d=(I(lambda q:1/np.sqrt(s*s-(c*e)**2*q**6),0,r)-V)*g;r-=d
        if abs(d)<1e-15*V: break
    return r
def edge(e,e0,e1,n=24):
    """points (eta,rho,z) of S at Gauss angles th in (0,pi/2) of the o-cone"""
    th=np.pi/2*(1-np.cos(np.pi*(np.arange(n)+.5)/n))/2*1.0;P=[];g=None
    for t in th[::-1]:
        F=lambda q:np.array(cone(e0,q[0],t,e))-np.array(cone(e1,q[0],q[1],e))
        q=fsolve(F,g if g is not None else [((e0**3+e1**3)/2)**(1/3),t],xtol=1e-14);g=q;r,z=cone(e0,q[0],t,e);P.append((q[0],r,z,np.abs(F(q)).max()))
    return th,np.array(P[::-1])
def area(e,e0,e1,n=24):
    th,P=edge(e,e0,e1,n);x=np.cos(2*th)            # chebyshev nodes in x; eta,rho/sin,z/cos analytic even in th
    from numpy.polynomial import chebyshev as C
    ex=lambda y:C.chebfit(x,y,n-1);tt=np.pi/2*x_;X=np.cos(2*tt);f=[ex(P[:,0]),ex(P[:,1]/np.sin(th)),ex(P[:,2]/np.cos(th))];v=[C.chebval(X,c) for c in f];d=[C.chebval(X,C.chebder(c))*-2*np.sin(2*tt) for c in f]
    et,r,z=v[0],v[1]*np.sin(tt),v[2]*np.cos(tt);de,dr,dz=d[0],d[1]*np.sin(tt)+v[1]*np.cos(tt),d[2]*np.cos(tt)-v[2]*np.sin(tt)
    G=et**4+e*e*r**4;H=et**2+e*e*r**2;A=e*r*r*et*et*(r*r-et*et)/H;pp=H/G*A*A+r*r*et*et*G/H
    return 2*2*np.pi*(np.pi/2*w_*np.sqrt(r*r*et*et*dz**2+pp*G*(dr**2-de**2))).sum(),P[:,3].max()
if __name__=='__main__':
    print('flat-limit check and coefficients: A/(pi tau^2)-1 = tau^4/t^4*(a+b eps^2), t=time to O from the middle')
    for d in (.1,.05,.025):
        e0,e1=(1+d/2)**(1/3),(1-d/2)**(1/3);tau=d/3;q=[area(e,e0,e1)[0]/(np.pi*tau*tau)-1 for e in (0,.3,.6,1.)];print(d,[x/d**4 for x in q],'b:',[(q[i]-q[0])/d**4/e**2 for i,e in ((1,.3),(2,.6),(3,1.))])
    print('large diamonds, o at eta=1, p at eta1; columns eps=0,.1,.3,.6,1,2,3')
    for e1 in (.9,.7,.5,.3,.2,.1,.05,.02):
        o=[area(e,1.,e1,28) for e in (0,.1,.3,.6,1.,2.,3.)];tau=(1-e1**3)/3;print(e1,'A/(pi tau^2):',' '.join('%.7f'%(a/np.pi/tau**2) for a,_ in o),'res %.0e'%max(b for _,b in o))
