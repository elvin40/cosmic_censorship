"""Pulses of width eps at the last ray, label (1-d,1), eps<<d: thin-pulse limit predicts E1/(K2K2)=1/2 for every pair."""
from e1ray import *
for d,S in ((.1,1e-3),(.03,1e-4)):
    for eps in (d/3,d/10,d/30,d/100):
        o=[]
        for N in (321,641,1281):
            x,v=grid('ray',N,S);j=np.abs(1-v-d).argmin();u=(1-v)/eps
            for f,h in ((np.exp(-u*u),np.exp(-u*u)),((u**2-.5)*np.exp(-u*u),np.exp(-(u-1)**2))):
                H=h[None];F=f[None];li,lj=np.array([j]),np.array([N-1]);q=[]
                for s in (.05,.1):
                    _,K,k=resp(v,s*H,F,li,lj);z=0*H;kf=resp(v,z,F,li,lj)[2][0,0];kh=resp(v,z,H,li,lj)[2][0,0];q.append((np.exp(-K[0])*k[0,0]-kf)/s**2/kf/kh)
                o.append(round(q[0],4));o.append(round(q[1],4))
        print('d',d,'eps/d %.3f'%(eps/d),'[pair1 s=.05,.1; pair2 s=.05,.1] for N=321,641,1281:',o,flush=True)
