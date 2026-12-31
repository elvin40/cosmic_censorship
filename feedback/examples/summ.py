import json,sys; from collections import Counter
R=[json.loads(l) for l in open(sys.argv[1])]; print(len(R),'seeds; err',Counter(r.get('err','')[:50] for r in R).most_common(4)); print('r1<.05:',sum(r.get('r1',9)<.05 for r in R),' r2<.02:',sum(r.get('r2',9)<.02 for r in R),' r2<1e-3:',sum(r.get('r2',9)<1e-3 for r in R),'mean sec',sum(r['sec'] for r in R)/len(R))
C=Counter()
for r in R:
    q=[x for x in (r.get('sol') or []) if x]
    if q: x=q[-1]; C[(len(q),round(x['P'],2),round(x['a'],3),round(x['mu'],3),round(abs(x['kap']),3),'tails %.0e %.0e'%(x['tail_t'],x['tail_x']))]+=1
for k,v in sorted(C.items(),key=lambda z:-z[1])[:60]: print(v,k)
print('unconverged with r2<3e-3:',sorted((round(r['P2'],2),'%.0e'%r['r2'],round(r['a2'],2),r['seed']) for r in R if r.get('r2',9)<3e-3 and not any(r.get('sol') or []))[:60])
