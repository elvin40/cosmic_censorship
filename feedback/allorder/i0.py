"""I0 = k_V + DK2[X] on one cone (units a=1/R=1), checked: direct one-cone code against
I0 = int [ g(E-P)P' + 2QP'/d + 2QP' + QdP' + Q d^-2 (2S1+S2-2UB-N) ] dd,  Q'=gP', g=exp int P'(1+1/d)"""
import numpy as np
from zform import cum,state
def I0(t,ga):
    x,J,S,E,e,U,be,P=state(t,ga);Pp=be**2;i=np.where(t>0,1/np.where(t>0,t,1),0);g=np.exp(cum(Pp*(1+i),t));Q=cum(g*Pp,t)
    B=cum(J,t);N=cum(J*J,t);S1=cum(t*ga**2,t);S2=cum(t*t*ga**2,t)
    return np.trapezoid(g*(E-P)*Pp+2*Q*Pp*i+2*Q*Pp+Q*t*Pp+Q*i*i*(2*S1+S2-2*U*B-N),t),Q[-1],np.trapezoid(e,t),E
if __name__=='__main__':
    from onecone import cone
    t=np.concatenate([[0],np.geomspace(1e-5,1e5,8000)]);v=t/(1+t);xx=np.linspace(0,1,6401)
    for A,w in ((.3,4),(1.5,4),(1.5,9)):
        h=A*np.cos(w*v);m=np.where(v<1,A*(np.sin(w)-np.sin(w*v))/w/np.maximum(1-v,1e-300),h);r=I0(t,(h-m)/(1+t));c=cone(xx,A*np.cos(w*xx));print(A,w,'I0',r[0],'cone',c[0]+c[2],'Qinf',r[1],c[0],'K2',r[2],c[1])
