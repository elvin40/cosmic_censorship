"""Independent check of diag.py by direct evolution (scheme of review_scan/dn.py) at the threshold of smooth data: S=(V-y) dK_c/dy, K_c(y)=K(y,y). Also the order test itself:
is K_c(y;s) at fixed y nondecreasing in s on both sides of the threshold (it must be if (E) holds)."""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../analytic',D+'/../pairing',D+'/../review_scan']
import numpy as np,dn,ev_lines as EL
for k in ('control','pair','ker'):
  for N in (600,1200):
    R,f=EL.L()[k];v=np.linspace(0,R,801)
    for it in range(4):
        h=f(v+1e-300);t=EL.thr(v,h,1e-15);z=dn.run(v,h*t);c=v[np.nanargmax(z[2])];v=dn.grid(R,N,c,10.**-(2+.5*it),.75)
    h=f(v+1e-300);t=EL.thr(v,h,1e-15);Kc=dn.run(v,h*t)[2];V=v[np.nanargmax(Kc)];S=(V-v)*np.gradient(Kc,v);l=-np.log(np.maximum(V-v,1e-300));o=[]
    for lo in np.arange(-.5,4.2,.53):
        g=(v<V)&(l>=lo)&(l<lo+.53)
        if g.sum()>3: o.append('%.2f:%.2f/%.2f'%(lo,S[g].min(),S[g].max()))
    K2=dn.run(v,h*t*(1-1e-3))[2];K1=dn.run(v,h*t*(1-2e-3))[2];K3=dn.run(v,h*t*(1+1e-3));y3=v[np.isfinite(K3[2])].max();K4=dn.run(v,h*t*(1+2e-3))[2]
    m=(v>.05*R)&(v<y3);print(k,N,'V %.5f'%V,'min/max of S on half log-periods of V-y (label=-log(V-y)):',' '.join(o),'| min dK_c/ds sub %.2e super %.2e'%(np.nanmin((K2-K1)[v>.05*R]),np.nanmin((K4-K3[2])[m])),flush=True)
