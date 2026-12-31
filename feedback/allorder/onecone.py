"""One-cone functionals at R=1 (rates per unit C dy). For G=K2: rate of lambda*(1-c*G) is -lambda*[kV*(1-c*K2)+c*dK2]. returns kV, K2, dK2 (exact derivative of K2 of the current cone along the exact flow),
and for S=1/2 R^-1... E2=int_0^1 P0^2/rho^2 (the form (1/2) a int_a^inf E^2, a=1/R) and its derivative dE2."""
import numpy as np,numba as nb
@nb.njit(cache=True,error_model='numpy')
def cone(x,h):
    N=len(x);k=np.zeros(N);th=np.zeros(N);ph=np.zeros(N);I=0.;L=0.;Q=0.;lg=np.zeros(N);ph[0]=h[0]
    for j in range(1,N):
        d=x[j]-x[j-1];I+=d*(h[j]+h[j-1])/2;ph[j]=I/x[j];th[j]=h[j]-ph[j]
        L+=d*(th[j]**2/x[j]+(th[j-1]**2/x[j-1] if j>1 else 0))/2;lg[j]=L
        Q+=d*(th[j]**2*np.exp(L)+th[j-1]**2*np.exp(lg[j-1]))/2;k[j]=Q/x[j]**2
    # inner vertex v=x[i]: sums from outer end; h piecewise linear
    P=np.zeros(N);T=np.zeros(N);kb=np.zeros(N);s0=0.;s1=0.;s2=0.;a0=0.;a1=0.;a2=0.
    # a0=int k, a1=int k phi, a2=int k (th^2-phi^2)
    for i in range(N-2,-1,-1):
        d=x[i+1]-x[i];s0+=d;f=(h[i]+h[i+1])/2;s1+=d*f;s2+=d*(h[i]**2+h[i]*h[i+1]+h[i+1]**2)/3
        a0+=d*(k[i]+k[i+1])/2;a1+=d*(k[i]*ph[i]+k[i+1]*ph[i+1])/2;a2+=d*(k[i]*(th[i]**2-ph[i]**2)+k[i+1]*(th[i+1]**2-ph[i+1]**2))/2
        m=s1/s0;P[i]=max(s2-s1*s1/s0,0.);T[i]=a2+2*m*a1-m*m*a0;kb[i]=a0/s0
    K2=0.;D=0.;E2=0.;DE=0.;f0=f1=f2=f3=0.
    for i in range(N-1):   # integrate over vertex
        r=1-x[i];g0=P[i]/r**2;g1=(T[i]+P[i]*(2*kb[i]-k[i]))/r**2;g2=P[i]**2/r**2;g3=(2*P[i]*T[i]+P[i]**2*(2*kb[i]-k[i]))/r**2
        if i>0:
            d=x[i]-x[i-1];K2+=d*(g0+f0)/2;D+=d*(g1+f1)/2;E2+=d*(g2+f2)/2;DE+=d*(g3+f3)/2
        f0,f1,f2,f3=g0,g1,g2,g3
    E=P[0];gb=np.exp(L)-k[-1]
    # a=1/R grows: da = gbar dy(C=1). d/dy [ (1/R) E2 ] = gbar*E2 + (DE - E^2)
    return k[-1],K2,D-E,E2,gb*E2+DE-E*E,E,L
def rate(x,h,c=1.,mu=0.):
    kV,K2,dK,E2,dE,E,L=cone(x,h);G=c*K2+mu*E2/2;return kV*(1-G)+c*dK+mu*dE/2,kV,G,K2,E,L
if __name__=='__main__':
    # check against flow: K2 along evolution via dn-like flow in labels
    import sys
    sys.path.insert(0,'../review_scan')
    from dn import rhs
    def lay(h,K,i,v):
        lam=np.exp(-K[i:]);r=np.concatenate([[0],np.cumsum((lam[1:]+lam[:-1])/2*np.diff(v[i:]))]);return r/r[-1],h[i:],r[-1]
    for N in (201,801,3201):
        v=np.linspace(0,1,N);h=1.4*np.cos(4*v)+v**3;K=np.zeros(N);a=np.zeros(N);b=np.zeros(N);o=np.zeros(3);rhs(v,h,K,0,N,a,b,o)
        n=max(1,N//800);eps=v[n];hp=h+eps*b;Kp=K+eps*a
        # second order step
        a2=np.zeros(N);b2=np.zeros(N);rhs(v,hp,Kp,n,N,a2,b2,o);hp=h+eps*(b+b2)/2;Kp=K+eps*(a+a2)/2
        c0=cone(v,h);X,H,R=lay(hp,Kp,n,v);c1=cone(X,H);print(N,'dK2 formula',c0[2],'quotient',(c1[1]-c0[1])/eps,'dE formula',c0[4],'quotient',(c1[3]-c0[3])/eps,'kV',c0[0],Kp[-1]/eps)
