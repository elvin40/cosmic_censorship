# numerical checks of the one-cone identities used in the report (a=1)
import numpy as np
from zform import cum,state
def ing(t,ga):
    x,J,S,E,e,U,be,P=state(t,ga);i=np.where(t>0,1/np.where(t>0,t,1),0);Pp=be**2
    return dict(x=x,J=J,E=E,e=e,U=U,be=be,P=P,Pp=Pp,i=i,B=cum(J,t),N=cum(J*J,t),S1=cum(t*ga**2,t),S2=cum(t*t*ga**2,t),S0=S)
def quant(t,ga):
    q=ing(t,ga);P,Pp,i,E,e,J,N,B,U,S1,S2=[q[k] for k in ('P','Pp','i','E','e','J','N','B','U','S1','S2')];T=np.trapezoid
    kap=T(e,t);E2=T(e*e,t);Y=T((P*i)**2,t)
    L=E-P;M=N*i*i
    Phi=E**2+T(P*(S2+2*S1)*i*i+L*M-.5*L**2+.5*e**2-2*P*J*B*i**3+(P*i)**2,t)
    Z0a=T((E-P)*Pp+2*P*Pp*i+2*P*Pp+P*t*Pp+P*i*i*(2*S1+S2-2*U*B-N),t)
    Z0b=T((E-P)*Pp+2*P*Pp*i+2*P*Pp+P*i*i*(2*S1-2*U*B)+P*(t*ga**2+S2*i*i)+Pp*(J*J-N*i),t)
    return kap,E,E2,Y,Phi,Z0a,Z0b
if __name__=='__main__':
    rng=np.random.default_rng(0);t=np.concatenate([[0],np.geomspace(1e-6,1e7,24001)]);v=t/(1+t);x=1+t;lo=9;ly=9
    for k in range(12):
        a=rng.standard_normal(6);n=np.arange(1,7)
        # h=sum a_n cos(n pi v): mean over [v,1] exact
        h=np.cos(np.pi*np.outer(v,n))@a;m=-(np.sin(np.pi*np.outer(v,n))/(np.pi*n))@a*x;ga=(h-m)/x
        ka,E,E2,Y,Phi,Za,Zb=quant(t,ga)
        r=(Za-ka*E)-(Phi+.5*E*E-.5*E2);lo=min(lo,(Phi-ka*E/60-.0025*E*E-.0045*Y)/(ka*E))
        print('Z0 forms rel diff %.1e  identity Z0-kE=Phi+E^2/2-E2/2: %.1e  Phi/(kE) %.3f'%((Za-Zb)/Za,r/Phi,Phi/ka/E))
    print('smallest surplus ratio',lo)
