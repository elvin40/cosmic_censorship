"""Order of the march, weak-limit prediction of a on the cone, CSS control (k^2=0.1 has drift: skipped), sum rule."""
from per import *
co=[(.25,0),(.05,.08)]
prev=pdd=None
for n in (100,200,400,800):
    S=march(center(P0,n,co),P0); s=slice_(S,0); f=fields(s); c=cone(S); q=np.array([f['a'],np.log(s['RC']),qform(s,s['h'],s['h']),c['a'].mean(),(c['ze']**2).mean(),c['ze'].mean(),abs(c['th']).max(),(1-S['gb']/S['g']).max()])
    print(n,np.round(q,7),'' if pdd is None or prev is None else np.round(pdd/(q-prev),2));
    if prev is not None: pdd=q-prev
    prev=q
for e in (.2,.1,.05,.025):
    S=march(center(P0,300,[(e,0)]),P0,L=60.); c=cone(S); w=2*np.pi/P0; pred=e*e*w*w*.5/(1+w*w); Q=[2*qform(s,s['h'],s['h']) for s in (slice_(S,i,1e-20) for i in range(0,300,75))]
    print('eps %.3f <a> %.6f weak prediction %.6f | Q over dxi in [0,60] only: 2Q'%(e,c['a'].mean(),pred),np.round(Q,4),'1-exp(-2<a>60)=%.4f'%(1-np.exp(-2*c['a'].mean()*60)))
