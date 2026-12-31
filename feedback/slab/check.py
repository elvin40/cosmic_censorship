"""Interior response of a Kerr black hole to a wave that enters through the event horizon.
Y = Delta^s R e^{i int K/Delta} in ingoing coordinates (v, phi_in): Y(r+)=1 regular; C = Y(r-).
Eq: Delta Y'' + [(1-s)Delta' - 2iK]Y' + [-2s - 2i w r + 4 i s w r - lam]Y = 0, K=(r^2+a^2)w-am.
Checks: (1) direct check of that ODE; (2) s=0 flux identity |T|^2 k- = k+ + |R|^2 k- ; (3) min |C| for s=2;
(4) large-w limit = geometric optics transport."""
import numpy as np
from scipy.integrate import solve_ivp
def lam(s,l,m,c,n=24):
    l0=max(abs(m),abs(s)); L=np.arange(l0,l0+n); C=np.zeros((n,n))
    for i,x in enumerate(L):
        C[i,i]=-m*s/(x*(x+1)) if x else 0
        if i+1<n:
            y=x+1; C[i,i+1]=C[i+1,i]=np.sqrt((y*y-m*m)*(y*y-s*s)/(y*y*(2*x+1)*(2*x+3)))
    A=np.diag(L*(L+1.)-s*(s+1))-c*c*C@C+2*c*s*C
    return np.linalg.eigvalsh((A+A.T)/2)[l-l0]+c*c-2*m*c
def coef(M,a,w,m,s,la):
    D=lambda r:r*r-2*M*r+a*a; dD=lambda r:2*(r-M); K=lambda r:(r*r+a*a)*w-a*m
    p=lambda r:(1-s)*dD(r)-2j*K(r); q=lambda r:-2*s-2j*w*r+4j*s*w*r-la
    return D,dD,K,p,q
def frob(r0,sg,M,a,w,m,s,la,x,mu=0,N=40):
    """Frobenius series at r0 with exponent mu, evaluated at r0+x."""
    d1=2*(r0-M); K0=(r0*r0+a*a)*w-a*m; K1=2*r0*w; K2=w
    P=[(1-s)*d1-2j*K0,(1-s)*2-2j*K1,-2j*K2]; q0=-2*s+(-2j*w+4j*s*w)*r0-la; q1=-2j*w+4j*s*w
    c=[1+0j]
    for n in range(1,N):
        k=n+mu; t=0
        t+=c[n-1]*((k-1)*(k-2)+P[1]*(k-1)+q0)
        if n>1:t+=c[n-2]*(P[2]*(k-2)+q1)
        c.append(-t/(d1*k*(k-1)+P[0]*k))
    X=np.array([x**i for i in range(N)]); c=np.array(c); k=np.arange(N)+mu
    pre=np.exp(mu*np.log(abs(x)))
    return pre*(c@X), pre*((c*k)@X)/x
def interior(M,a,w,l,m,s):
    rp,rm=M+np.sqrt(M*M-a*a),M-np.sqrt(M*M-a*a); la=lam(s,l,m,a*w); D,dD,K,p,q=coef(M,a,w,m,s,la)
    h=.04*(rp-rm); y0,y1=frob(rp,-1,M,a,w,m,s,la,-h)
    S=solve_ivp(lambda r,y:[y[1],-(p(r)*y[1]+q(r)*y[0])/D(r)],[rp-h,rm+h],[y0,y1],rtol=1e-11,atol=1e-13,method='DOP853')
    y,yp=S.y[:,-1]; mu=s+2j*K(rm)/dD(rm)
    if abs(mu-round(mu.real))<1e-9: return None
    A,Ap=frob(rm,1,M,a,w,m,s,la,h); 
    B,Bp=frob(rm,1,M,a,w,m,s,la,h,mu); W=A*Bp-Ap*B
    return (y*Bp-yp*B)/W,(A*yp-Ap*y)/W,K(rp),K(rm)
if __name__=="__main__":
    M=1.; err=0; t0=[]
    for a in(.3,.7,.95):
        for l,m in((1,0),(1,1),(2,2),(2,-1)):
            for w in np.linspace(-1.5,1.5,31)+.0137:
                T,R,kp,km=interior(M,a,w,l,m,0); err=max(err,abs(km*(abs(T)**2-abs(R)**2)-kp)/(abs(km)*(abs(T)**2)+abs(kp)))
                t0.append((abs(T),a,l,m,w,kp/km))
    print("s=0 identity K-(|T|^2-|R|^2)=K+ : max relative error %.1e"%err); print("s=0 min |T|, (a,l,m,w,K+/K-):",min(t0)); assert err<1e-6
    g=[(abs(interior(M,a,w,l,m,2)[0]),a,l,m,round(w,4)) for a in(.3,.7,.95) for l,m in((2,0),(2,1),(2,2),(2,-2),(3,2)) for w in np.linspace(-3,3,121)+.0137]
    print("s=2 min |C| on the grid:",min(g)); print("s=2 max |C|:",max(g))
    for w in(5,10,20,40):
        a,l,m,s=.7,2,0,2; rp,rm=1+np.sqrt(1-a*a),1-np.sqrt(1-a*a); r=np.linspace(rp,rm,4001); la=lam(s,l,m,a*w,60)
        # leading order: Y'/Y = -q/p with w -> infinity at fixed lam/w
        K=(r*r+a*a)*w-a*m; f=(-2j*w*r+4j*s*w*r-la)/(2j*K); go=np.exp(np.trapezoid(f,r))
        print("w=%d  C=%s  first-order transport=%s  ratio-1=%.3f"%(w,np.round(interior(M,a,w,l,m,s)[0],4),np.round(go,4),abs(interior(M,a,w,l,m,s)[0]/go-1)))
