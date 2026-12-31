"""HT_25 in the independent interior code echoing/per.py"""
import sys,json; sys.path.insert(1,'../echoing'); import per; import numpy as np
u=np.array([x for x in map(json.loads,open('st/HT.jsonl')) if x['sd']==25][0]['u']); K=8; P=2*np.exp(u[-1])
for D in (.03,.02):
    n=int(round(P/D)); d=P/n; U=np.arange(n)*2/n; w=np.pi*np.arange(1,2*K,2); S=per.march(np.cos(np.outer(U,w))@u[:K]+np.sin(np.outer(U,w))@u[K:2*K],P,L=P+62)
    if S is None: print('no interior'); continue
    Kc=np.log(2*S['RV'][:,0])+np.arange(S['m']+1)*d; V=np.arange(S['m']+1)*d; r=np.gradient(Kc,d)
    for a in (45,60): j=(V>a)&(V<a+P); print('P %.3f step %.3f window %d: rate min %.5f mean %.5f'%(P,d,a,r[j].min(),r[j].mean()),flush=True)
