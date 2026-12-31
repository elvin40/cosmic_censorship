import sys; F=sys.argv[1:]; sys.argv=[sys.argv[0]]
from trap import *
for l in open('st/HT.jsonl'):
    x=json.loads(l)
    if 'u' in x and 'HT_%d'%x['sd'] in F:
        u=np.array(x['u'])
        for i in (0.,.25,.5,.75):
            sp,xm,m=data(u,True,i); xm=min(xm,1.5)
            for N in (1601,3201):
                v,vp=clus(xm,N,1.,1e-3); A,E,C,T,last,n=go(v,vp,sp(v),trap=True); print('HT_%d'%x['sd'],i,'xmax %.4f N %d'%(xm,N),'TRAPPED label %.5f r %.4f center label %.4f 1-2m/r %.3f err %.0e'%(v[int(T[1])],T[2],v[int(T[0])],T[4],T[5]) if np.isfinite(T[0]) else 'none; last center %.4f active to %.4f max mu %.4f'%(v[max(last,0)],v[n-1],np.nanmax(C[:,4])),flush=True)
