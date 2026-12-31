"""Resonant quadratic form at D=1 in x=log p+, critical norm = int |beta|^2 dx: kernel c*sin(th1)*sin(th2) (th=angle to ray)."""
import numpy as np
c=dict(vac_axis_polarized=lambda x:-.5j*np.sign(x)*np.exp(-abs(x)),vac_m0=lambda x:-1j*np.sign(x),
 vac_m3=lambda x:-1j*np.sign(x)*np.exp(-1.5*abs(x)),
 )
for n in (400,800):
  for X in (6,12,18):
    x=np.linspace(-X,X,n);h=x[1]-x[0];d=x[None]-x[:,None];w=np.outer(1/np.cosh(x/2),1/np.cosh(x/2))*h
    print(n,"range e^",X,{k:round(np.linalg.norm(f(d)*w,2),4) for k,f in c.items()})
from resonant import avg
for X in (3,6,9):
  r=[]
  for n in (24,48):
    x=np.linspace(-X,X,n);h=x[1]-x[0]
    K=np.array([[avg(np.exp(a),np.exp(b),1.,32)[1:].sum() if a!=b else 0 for b in x] for a in x])*np.outer(1/np.cosh(x/2),1/np.cosh(x/2))*h
    r.append(np.linalg.norm(K,2))
  print("metric eta+h1 only, axis: range e^",X,"norm at 24, 48 points",r)
