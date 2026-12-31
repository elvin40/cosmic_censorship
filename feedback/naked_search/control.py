"""Positive control for 'depth without tuning', and test of the feeding scenario. Profile h = -p*(-L), L = (1/2) log((1-v)^2+eps^2), with a cutoff: it accumulates at v=1 down to the width eps. For fixed p (no tuning) D(eps) is followed for eps = 1e-2 ... 1e-10.
Also h = p*sign-changing log-periodic profile. One JSON line per (profile,p)."""
import sys,os,json;D_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D_)
import numpy as np,dn
from dn import *
from families import cut
H=dict(log=lambda v,p,e:p*.5*np.log((1-v)**2+e*e)*cut(v,3.),osc=lambda v,p,e:p*np.cos(3.65*.5*np.log((1-v)**2+e*e))*cut(v,3.))
for nm,ps in (('log',(.05,.1,.15,.2,.25,.3,.4)),('osc',(.1,.2,.3,.4,.5,.6,.8))):
    for p in ps:
        r=[]
        for q in range(2,11):
            e=10.**-q;x=[]
            for N in (801,1601):
                dn.AUX[0]=(1.,e);o=depth(lambda v:H[nm](v,p,e),N=N,start=(1.,max(e,1e-3)));x.append((o['cls'],round(o['D'],3)))
            r.append((q,*x))
        print(nm,p,r,flush=True);open(D_+'/control.jsonl','a').write(json.dumps(dict(profile=nm,p=p,D=r))+'\n')
