"""Validation: threshold by bisection, exponent gamma from D(delta) on both sides, echo period from the central field. The chain of re-tunings is in chain.py. -> validate.jsonl"""
import sys,json,time;sys.path.insert(0,'feedback/naked_search')
import numpy as np
from dn import *
OUT=open('feedback/naked_search/validate.jsonl','a')
def put(**q): s=json.dumps(q);print(s[:700],flush=True);OUT.write(s+'\n');OUT.flush()
G=lambda v,p:p*(v/.5)**2*np.exp(-((v-.8)/.25)**2)
if 1:
  for N in (601,801,1601,3201):
    t=time.time();ps,g,D0,S_,H=zoom(G,.45,.55,2.15,N=N);S={}
    d=10**-np.linspace(2,12,51)
    for sg in (-1,1):
        r=[single(lambda v:G(v,ps*(1+sg*x)),g) for x in d];D=np.array([q[1] for q in r]);L=-np.log(d)
        # linear + periodic part, period free: scan
        best=None
        for P in np.linspace(3.5,5.7,221):          # period of log D wiggle in log(1/delta): Delta/(2 gamma)
            M=np.stack([L*0+1,L,np.cos(2*np.pi*L/P),np.sin(2*np.pi*L/P),np.cos(4*np.pi*L/P),np.sin(4*np.pi*L/P)],1);c,*_=np.linalg.lstsq(M,D,rcond=None);e=np.sqrt(np.mean((M@c-D)**2))
            if best is None or e<best[0]: best=(e,P,c[1])
        S[sg]=dict(gamma=best[2],Delta=2*best[1]*best[2],rms=best[0],cls=sorted({q[0] for q in r}),Dmax=float(D.max()))
    put(test='gamma',N=N,ps=ps,hist=H,disp=S[-1],coll=S[1],t=time.time()-t)
