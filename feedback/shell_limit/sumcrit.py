import json,numpy as np
R=[json.loads(l) for l in open('crit.jsonl')]
for k in range(5):
    for N in (1201,2401):
        q=[r for r in R if r['k']==k and r['N']==N]
        if not q: continue
        print(k,N,len(q),'e min %.1e'%min(r['e'] for r in q),'min RT %.4f RP %.4f Gd %.4f TC/S %.4f'%tuple(min(r[a][0] for r in q) for a in ('RT','RP','Gd','TC/S')),'max cerr %.0e'%max(r['cerr'] for r in q))
        for e in (1e-2,1e-4,1e-6,1e-8):
            z=[r for r in q if abs(np.log10(r['e']/e))<.01]
            if z: print('   e=%.0e'%e,'late (y/cr: T, P, RT, RP)',{a:[float('%.4g'%b) for b in x] for a,x in z[0]['late'].items()})
