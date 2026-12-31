"""Second order, flat rays. psi=r phi=f(V)-f(u), h=f'. On the ray V: r=V-u, zeta=h(u)-mean_[u,V]h.
Srel(V)=2pi int u(1-u/V)h^2 du (coherent state, improved stress tensor): dS/dV=2pi int (u/V)^2 h^2>=0.
E(V)=2pi int r(1-r/V) zeta^2 dr (minimal stress tensor), K2(V)=int (1-r/V) zeta^2 dr/r. Which are monotone in V?"""
import numpy as np
n=1200;u=(np.arange(n)+.5)/n;rng=np.random.default_rng(1);d=1/n;worst=dict(S=9,S_over_V2=9,E=9,K2=9)
for q in range(60):
    h=sum(rng.normal()*np.sin(k*np.pi*u+rng.uniform(0,6)) for k in range(1,9));F=np.r_[0,np.cumsum(h)*d];o={k:[] for k in worst}
    for J in range(300,n+1,30):
        V=J*d;x=u[:J];r=V-x;z=h[:J]-(F[J]-(F[:J]+h[:J]*d/2))/r;z[-1]=0
        S=np.sum(x*(1-x/V)*h[:J]**2)*d;o['S'].append(S);o['S_over_V2'].append(S/V**2);o['E'].append(np.sum(r*(1-r/V)*z**2)*d);o['K2'].append(np.sum((1-r/V)*z**2/r)*d)
    for k in o: worst[k]=min(worst[k],np.min(np.diff(o[k]))/np.max(o[k]))
print('most negative relative step in V over 60 random data:',{k:round(float(v),4) for k,v in worst.items()})
