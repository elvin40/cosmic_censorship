"""Exact decomposition M = ray-displacement phases + eikonal phases + M0 + Tb - Ta  (all signs, helicities), 40 digits,
and M0 = variation of F2 for a WKB wave 2 (momentum, polarization) and actual ray direction."""
from small_angle import *
import random
random.seed(1); w0=dict.fromkeys(['decomp','var','c','kappa','A2','sizeM0','sizeTa','lowhigh'],mp.mpf(0))
for n in range(4000):
    lg=lambda x,y: mp.mpf(10)**random.uniform(x,y)
    r1,r2=lg(-3,3),lg(-3,3); th1,th2=min(lg(-5,.5),mp.mpf(3.1)),min(lg(-5,.5),mp.mpf(3.1)); f1_,f2_=random.uniform(0,6.28),random.uniform(0,6.28)
    if n%3==0: th2=th1*(1+lg(-6,-1)); f2_=f1_+lg(-6,-1); 
    s1,s2,h1,h2=[random.choice([1,-1]) for _ in range(4)]
    p,e1=vec(r1,th1,mp.mpf(f1_),s1,h1);q,e2=vec(r2,th2,mp.mpf(f2_),s2,h2)
    S=scal(p,e1,q,e2); a_,b_,c_,u_,v_,P_,D1,D2,t1,t2=S
    m=-P_/(t1*t2);c1=D1/t1;c2=D2/t2;A=-a_/t2;Bb=-b_/t1
    kap=c_+Bb*u_/c1+A*v_/c2-m*u_*v_/(c1*c2)
    M=fM(*S)-ray(*S)-ray(*swap(S))
    Ph=(Bb**2*u_**2/c1*t1/t2+A**2*v_**2/c2*t2/t1)/(4*m)
    M0=-u_**2*v_**2/(4*c1*c2)+(Bb**2*u_**2/c1+A**2*v_**2/c2+2*c_*(A*v_+Bb*u_)+(c_**2-kap**2)*c1)/(4*m)
    Ta=c_**2*(c1-c2)*t1/(4*m*(t1+t2)); Tb=kap**2*c1*(c1-c2)*t1/(4*m*(D1+D2))
    dec=abs(M-Ph-M0-Tb+Ta)/(1+abs(M)+abs(Tb)+abs(Ta))
    # variation of F2
    f1=-t1*u_**2/(2*D1);F2=-t2*v_**2/(2*D2);lam=a_**2/(2*P_)
    e2v1=-(u_*c_-b_*u_**2/D1/2);qv1=-(u_*a_-P_*u_**2/D1/2)
    de2L=c_*u_/2+(a_*c_*D1-a_*b_*u_)/(2*P_)-a_*c_*t1*D2/(2*P_*t2)
    var=F2*(t1*lam/t2-(D1*lam+qv1-f1*D2)/D2)-t2*v_/D2*(de2L+e2v1-f1*v_)
    X=dict(decomp=dec,var=abs(var-M0)/(1+abs(M0)),c=abs(abs(c_)-(m if h1*s1*0+h1==h2 else 2-m)),kappa=min(abs(kap),abs(abs(kap)-2)),A2=abs(abs(A)**2-m*(2-m)),
      sizeM0=abs(M0)*mp.sqrt(m),sizeTa=abs(c_**2*(c1-c2)/m)*mp.sqrt(m),lowhigh=mp.mpf(0))
    for k in X: w0[k]=max(w0[k],X[k])
for k in w0: print(k,mp.nstr(w0[k],5))
