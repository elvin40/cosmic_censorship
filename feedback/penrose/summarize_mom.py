"""Summary of momentum.jsonl; the lowest cases of each class are recomputed at 40 and 52 points per direction."""
import json, collections, numpy as np
from momentum import ev
R=[json.loads(l) for l in open('momentum.jsonl')]
c=collections.Counter(d.get('failed','ok').split(':')[0] for d in R); print(len(R),dict(c))
rows=[]
for d in R:
    for s in ('fut','past'):
        if s in d and d['m2']>0:
            q=d['p']['mu2']/d['p']['mu1']; P=np.hypot(d['p']['P1'],d['p']['P2'])/d['m2']**.5
            rows.append(dict(m=d[s]['margin'],pl=d[s]['plain'],k=d[s]['kind'],chi=abs(d['J'])/d['m2'],P=P,q=q,i=d['i'],s=s,p=d['p']))
print('surfaces',len(rows),'max chi %.3f max P/m %.2f'%(max(r['chi'] for r in rows),max(r['P'] for r in rows)))
cl={'one puncture':lambda r:r['q']==0,'one puncture, chi>.3 or P/m>.3':lambda r:r['q']==0 and (r['chi']>.3 or r['P']>.3),
    'two punctures, common horizon':lambda r:r['q']>0 and r['k']=='common','two separate horizons':lambda r:r['k']=='separate',
    'two separate horizons, mu2/mu1>.2':lambda r:r['k']=='separate' and r['q']>.2,'two separate, chi>.3':lambda r:r['k']=='separate' and r['chi']>.3,
    'two punctures, chi>.8':lambda r:r['q']>0 and r['chi']>.8}
for n,f in cl.items():
    X=sorted((r for r in rows if f(r)),key=lambda r:r['m']); print('\n%s: %d surfaces, %d negative at 28'%(n,len(X),sum(r['m']<0 for r in X)))
    seen=set()
    for r in X:
        if r['i'] in seen: continue
        seen.add(r['i'])
        if len(seen)>3: break
        print('  i %d %s chi %.3f P/m %.3f mu2/mu1 %.3f plain %.4e | 28: %.6e'%(r['i'],r['s'],r['chi'],r['P'],r['q'],r['pl'],r['m']),*['%d: %.6e'%(N,ev(r['p'],N,M).get(r['s'],{}).get('margin',9)) for N,M in ((40,50),(52,60))],flush=True)
neg=[r for r in rows if r['m']<0 and r['s']=='fut']; w=[ev(r['p'],60,64).get('fut',{}).get('margin',-9) for r in neg]
print('\nnegative at 28:',len(neg),'; lowest of these at 60: %.3e'%(min(w) if w else 0))
