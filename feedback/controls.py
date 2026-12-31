import numpy as np,json
from evo import *
r={}
for N in (32,48,64,96):
    o=Ops(N); h=gauss(3*o.x,0.25); R=3.;u=0;dt=12./96**2/2
    for i in range(int(1.0/dt)): h,R,du=step(o,h,R,dt); u+=du
    b,g,gb=o.geo(h); xs=np.linspace(0.05,1,9); r[N]=np.r_[o.ev(h,xs),R,u,1-gb[-1]/g[-1]]
    # independent check of the unused u-mass equation on the outer ray: d mu/dt = mu-(1-mu) zeta^2, t=-ln R
    def st(h): b,g,gb=o.geo(h); return 1-gb[-1]/g[-1], (o.A@h)[-1]
    h2,R2,_=step(o,h,R,dt); h3,R3,_=step(o,h2,R2,dt); m1,f1=st(h);m2,f2=st(h2);m3,f3=st(h3)
    d=-np.log(R3/R); z=(f3-f1)/d; res=(m3-m1)/d-(m2-(1-m2)*z*z)
    print(N,'mu(R)=',m2,'zeta=',z,'u-mass residual',res); r[f'res{N}']=res
for N in (32,48,64): print(N,'max diff to N=96',np.abs(r[N]-r[96]).max())
o=Ops(48); a=[]
for dt in (4e-3,2e-3,1e-3,5e-4):
    h=gauss(3*o.x,0.25);R=3.;u=0
    for i in range(round(.8/dt)): h,R,du=step(o,h,R,dt);u+=du
    a.append(np.r_[h,R,u])
d=[np.abs(a[i]-a[i+1]).max() for i in range(3)]; print('time step diffs',d,'orders',np.log2(d[0]/d[1]),np.log2(d[1]/d[2]))
json.dump({'space':{N:float(np.abs(r[N]-r[96]).max()) for N in (32,48,64)},'umass':{N:float(r[f'res{N}']) for N in (32,48,64,96)},'time':[float(x) for x in d]},open('controls.json','w'))
for p in (0.1,0.2,0.25,0.3,0.35,0.4,0.5,0.7):
    out,L,_=evolve(Ops(64),gauss(3*Ops(64).x,p),3.); print(p,out,L[-1],'peak mu',L[:,2].max())
