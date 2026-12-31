"""Refinement of the advslow minimizers, and the same data in the weak-field limit (s=0.05 s*)."""
from advslow import *
D=[json.loads(l) for l in open('advslow.jsonl')]
for d in D[:4]:
    q=d['q']
    for x in (d['x'],.05):
        for N in (601,1201,2401):
            v=gr(N,q,x);f=h(v,q);s=thr(v,f,20) if N==601 else s;n,R,pk,J,L=run(v,x*s*f)
            print(d['x'],'at',x,N,'gap/(K(K+T)) %.4f (y %.4g v %.4g) strong %.4f (y %.4g v %.4g)'%tuple(J[:6]),flush=True)
