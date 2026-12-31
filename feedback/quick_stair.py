"""Threshold amplitude t(q) along a second parameter q: data G(v,1,.3) - q G(v,2,.25). Smooth curve, or kinks/staircase?"""
import sys,os,time,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/refcode')
from lines import *
N=int(sys.argv[1]);v,vp=lin(5.,N);qs=np.linspace(0,1.6,81);P='quick_stair_%d.npy'%N
t=np.load(P) if os.path.exists(P) else np.full(len(qs),np.nan);t0=time.time()
for i,q in enumerate(qs):
    if np.isnan(t[i]): t[i]=thr(v,vp,G(v,1.,.3)-q*G(v,2.,.25),1e-10);np.save(P,t)
d1=np.diff(t)/np.diff(qs);d2=np.diff(d1)
print('N',N,'time %.0fs'%(time.time()-t0));print('t :',np.round(t[::4],5));print('dt/dq:',np.round(d1[::4],4))
print('largest |second difference| / median:',np.round(np.sort(np.abs(d2))[-5:]/np.median(np.abs(d2)),1),'at q =',np.round(qs[1:-1][np.argsort(np.abs(d2))[-5:]],3))
