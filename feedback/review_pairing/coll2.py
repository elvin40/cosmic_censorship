"""The one collapsing midpoint (pair 2243): outcome along the line x*h1 near its threshold, refined, two codes."""
from mid import *
sys.path[:0]=[FB+'redshift',FB+'review_scan'];import dn
sd=2243
for N in (300,600,1200,2400):
    g=np.random.default_rng(sd);v=lin(N);f1,f2=g.choice(FM,2);h=rnd(g,v,f1);s=thr(v,h,1e-9);X=1+np.r_[-.05,-.02,-.01,-.007,-.005,-.004,-.003,-.002,-.0015,-.001,-.0007,-.0004,-.0002,-1e-4,-1e-5,1e-5,1e-4,1e-3,.01]
    o=[allK(v,h*s*x) for x in X];print(f1,N,'thr %.8f'%s,' '.join('%d/%.2f'%(q[0],np.nanmax(q[2])) for q in o),'first rays at collapse',[round(float(v[min(q[1],N)]),4) for q in o if q[0]],'dn',''.join(str(int(dn.run(v,h*s*x,.9995)[0])) for x in X),flush=True)
