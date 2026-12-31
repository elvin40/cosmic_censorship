"""Second discretization: evaluates stored minimizers with allorder/onecone.py (h on a grid of [0,1]). Run with pairing/.venv python."""
import sys,json,glob,numpy as np
sys.path.insert(0,'../allorder')
from onecone import rate
for fn in ('attack_I.jsonl','attack_I2.jsonl','deep_I.jsonl','attack_I_final.jsonl','attack_I_final2.jsonl'):
    D=[json.loads(l) for l in open(fn)];D=[d for d in D if d['A']<1e5 and abs(d['refined']-d['best'][0])<.05];D.sort(key=lambda d:d['refined'])
    for d in D[:3]:
        lo,hi=d['box'];nd=len(d['y']);r=[]
        for n in (4001,16001):
            t=np.r_[0,np.geomspace(10**(lo-2),10**(hi+4),n)];lt=np.log10(np.maximum(t,1e-300));ga=np.interp(lt,np.linspace(lo,hi+1,nd),d['y'])/np.maximum(t,10**lo)*(lt<=hi+1)
            J=np.r_[0,np.cumsum((ga[1:]+ga[:-1])/2*np.diff(t))];h=(1+t)*ga-J+J[-1];x=t/(1+t);x[-1]=1.;h[-1]=0.
            f=lambda s:rate(x,s*h,1.,1.);a,b=0.,1.
            while f(b)[2]<d['G']: b*=2
            for _ in range(60):
                m=(a+b)/2
                if f(m)[2]>d['G']: b=m
                else: a=m
            I,k,G,K2,E,L=f(b);r.append(I/(k*G))
        print(fn,'G',d['G'],'core %.4f'%d['refined'],'second code %.4f %.4f'%tuple(r),'A %.4g'%L,flush=True)
