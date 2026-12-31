"""h0 = r: critical ray v_c, and for rays v>v_c the time T(v) and radius rho(v) at which mu(edge) reaches 0.95 (proxy for the horizon). N check."""
import numpy as np, json
from evo import Ops
from convex import rk
from shells import run,bis,ops
res={}
for N in(48,64):
    o=ops(N);vc=bis(lambda R:run(o.x*R,R,N,.95,2e-3)[0],0,6,22);t=[]
    for e in(-.1,-.01,-1e-3,1e-4,1e-3,1e-2,.1,.5):
        R=vc*(1+e);h=o.x*R;u=0;R0=R
        while R>2e-3*R0:
            b,g,gb=o.geo(h);mu=1-gb/g
            if mu.max()>.95: break
            d=min(8./N**2,1./N)*R/gb[-1];h,R=rk(o,h,R,d);u+=d
        t.append((e,'trapped' if R>2e-3*R0 else 'arrives',u,R/R0,float(mu[-1]),float((o.D@h)[0]/R)))
    res[N]=(vc,t);json.dump(res,open('ray_table.json','w'),default=float);print(N,'v_c',vc);[print('  v/v_c-1=%g %s u=%.5f rho/v=%.4f mu_edge=%.3f a=%.3g'%x) for x in t]
