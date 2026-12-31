"""independent checks of the rising state near solution 4 (st/refc.jsonl, known4, K=20)"""
import sys; sys.argv=[sys.argv[0]]; sys.path.insert(1,'../echoing')
from trap import *; import per
x=[json.loads(l) for l in open('st/refc.jsonl')]; z=[y for y in x if y['name']=='known4'][0]['rows'][-1]; u=np.array(z['u']); K=20; P=2*np.exp(u[-1]); np.savez('st/rising_C4.npz',u=u,alt=True)
for D in (.02,.0125):
    n=int(round(P/D)); d=P/n; U=np.arange(n)*2/n; w=np.pi*np.arange(1,2*K,2); S=per.march(np.cos(np.outer(U,w))@u[:K]+np.sin(np.outer(U,w))@u[K:2*K],P,L=P+22)
    if S is None: print('per.py no interior'); continue
    Kc=np.log(2*S['RV'][:,0])+np.arange(S['m']+1)*d; V=np.arange(S['m']+1)*d; r=np.gradient(Kc,d); j=(V>18)&(V<18+P); print('per.py step %.4f: rate min %.5f mean %.5f max %.4f'%(d,r[j].min(),r[j].mean(),r[j].max()),flush=True)
for i in (0.,.25,.5,.75):
    sp,xm,m=data(u,True,i); xm=min(xm,1.5)
    for N in (1601,3201): v,vp=clus(xm,N,1.,1e-3); A,E,C,T,last,n=go(v,vp,sp(v),trap=True); print('evolution phase',i,N,'trapped: label %.5f r %.6f (t=%.2f, half period %.2f) center label %.4f err %.0e'%(v[int(T[1])],T[2],-np.log(T[2]),P/2,v[int(T[0])],T[5]) if np.isfinite(T[0]) else 'none: last center label %.5f max mu %.4f'%(v[max(last,0)],np.nanmax(C[:,4])),flush=True)
