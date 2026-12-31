"""Family showing that kappa<=k0 does not imply I0>=0 (Section 6). gamma=alpha/tau on [delta,1], 0 on [1,J1^2], -c/tau on [J1^2,2J1^2], 0 after (gamma const on [0,delta]).
Inner part (closed form, L=log(1/delta)): J1=alpha(1+L), kappa_in=alpha^2(1/2+L). Outer part s>=1 by quadrature. The part s<1 of int g P' KK is bounded by exp(-(remaining A at 1)) and is dropped."""
import numpy as np
def fam(k0,J1,n=200001):
    # kappa_in=k0/2: alpha^2(.5+L)=k0/2, alpha(1+L)=J1
    from scipy.optimize import brentq
    L=brentq(lambda L:J1**2*(.5+L)/(1+L)**2-k0/2,1,1e9);al=J1/(1+L);c=np.sqrt(k0/2/np.log(2))
    s=np.unique(np.r_[np.geomspace(1,J1**2,n),np.geomspace(J1**2,2*J1**2,n),np.geomspace(2*J1**2,1e7*J1**2,n)])
    lo,hi=J1**2,2*J1**2;ga=np.where((s>=lo)&(s<=hi),-c/s,0);cum=lambda f,f0=0:f0+np.r_[0,np.cumsum((f[1:]+f[:-1])/2*np.diff(s))];tail=lambda f:np.r_[np.cumsum(((f[1:]+f[:-1])/2*np.diff(s))[::-1])[::-1],0]
    m=np.clip(s,lo,hi);J=J1-c*np.log(m/lo)
    # inner state at s=1: J(tau)=J1+al*log tau on [delta,1] (delta->0 corrections O(delta))
    B=cum(J,J1-al);N=cum(J*J,J1**2-2*J1*al+2*al**2);S1=al**2*(.5+L)+c*c*np.log(m/lo);S2=al**2+c*c*(m-lo)
    e=c*c*(1/m-1/hi)*(s<hi);nn=c*c*np.log(hi/m);U=J/s;Pp=(ga-U)**2;T=s[-1];b=B/s**2
    R=tail(Pp/s)+J[-1]**2/2/T**2;w=tail(b*b)+J[-1]**2/T;rem=tail(Pp*(1+1/s))+J[-1]**2/T;g=np.exp(-rem)
    KK=5*e+3*J**2/s+J**2-N/s+2*R+(2*S1+S2)/s+2*nn-3*w+s*b*b;kap=S1[-1]
    I=lambda f:float(np.sum((f[1:]+f[:-1])/2*np.diff(s)));Q=I(g*Pp);return dict(k0=k0,kappa=float(kap),J1=J1,log10_1_over_delta=L/np.log(10),I0_over_Q=I(g*Pp*KK)/Q,Q=Q,rem_at_1=float(rem[0]),predicted_slope=-.263*J1*np.sqrt(k0))
if __name__=='__main__':
    for k0 in (1,.1,.01):
        for x in (3,10,30,100): print({k:float('%.5g'%v) for k,v in fam(k0,x/np.sqrt(k0)).items()})
