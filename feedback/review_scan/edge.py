"""Refinement of the apparent (E) violation: rays just before the first singular ray v_*. K(R;s) as s -> s_R(R) from below, against the bound of REDSHIFT 3.3.2: K <= -log(1-(s/s_R)^2). dn.py and red.py."""
import sys,numpy as np
sys.path.insert(0,'../redshift');sys.path.insert(0,'../scan')
import dn,red
from dn import grid
P=.227777427554514
D={'pow_0.4':(1.6,lambda r:np.abs(1-r*r)**.4),'L1 cut at R=1.9':(1.9,lambda r:red.gauss(r,P,.35)),'L1 cut at R=1.2':(1.2,lambda r:red.gauss(r,P,.35))}
def thr(f):
    a=.05
    while f(a):a*=1.1
    lo,hi=a/1.1,a
    while hi-lo>1e-12*hi:
        m=(lo+hi)/2
        if f(m): lo=m
        else: hi=m
    return lo
def main():
  for k,(R,f) in D.items():
      for N in (1000,2000,4000):
          v=np.linspace(0,R,N+1);h=f(v+1e-12);sR=thr(lambda s:dn.run(v,s*h)[0]==0)
          r=v[1:];s2=thr(lambda s:red.q(r,s*h[1:])[0]==0)
          o=[]
          for e in (1e-1,1e-2,1e-3,1e-4,1e-5,1e-6):
              a=dn.run(v,sR*(1-e)*h);b=red.q(r,s2*(1-e)*h[1:]);o.append('%.0e: %.3f/%.3f/%.2f mu %.3f'%(e,a[2][-1],b[6][N-6],-np.log(1-(1-e)**2),a[4]))
          print(k,N,'s_R dn %.7f red %.7f'%(sR,s2),'| eps: K dn / K red(5 rays inside) / bound',' ; '.join(o),flush=True)

if __name__=='__main__': main()
