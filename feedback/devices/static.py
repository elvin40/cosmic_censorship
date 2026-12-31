"""exact static solution phi=omega t of the reflection family: th=r^e om/(N E), E=exp(delta), d delta/d log r=th^2, M_r=N th^2. K along the ray=int a dlog r. compare with (1/2)log(1/(1-th_out^2/e))"""
import numpy as np
from scipy.integrate import solve_ivp
for e in(1,.5,.25,.1,.03,.01,.003):
    o=[]
    for om2 in(.2,1,5):                       # Omega=om^2/(2e) at r=1
        def f(x,y):                           # x=log r; y=mu,delta,K
            N=1-y[0];t2=2*e*om2*np.exp(2*e*x)/(N*N*np.exp(2*y[1]));return[N*t2-y[0],t2,y[0]/N]
        x0=-14/e;m0=2*e*om2*np.exp(2*e*x0);s=solve_ivp(f,(x0,0),[m0/(1+2*e),m0/2/e,m0/2/e/(1+2*e)],rtol=1e-10,atol=1e-14,method='LSODA')
        m,d,K=s.y[:,-1];N=1-m;t2=2*e*om2/(N*N*np.exp(2*d));o.append('K %.4f law %.4f th^2/e %.4f'%(K,-.5*np.log(max(1-t2/e,1e-99)),t2/e))
    print(e,o)
