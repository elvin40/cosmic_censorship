import json,sys
R={(r['line'],r['eps'],r['N']):r for r in map(json.loads,open('near.jsonl')) if 'line' in r}
print('errors',[ (r['key'],r['error']) for r in map(json.loads,open('near.jsonl')) if 'error' in r])
for side in 'ba':
    print('side',side)
    for k in dict.fromkeys(x[0] for x in R):
        for N in (401,801,1601):
            E=[e for e in (.3,.1,.01,1e-3,1e-4,1e-5,1e-6,1e-7,1e-8) if (k,e,N) in R]
            if E: print('%-18s %4d'%(k,N),' '.join('%9.2e'%(R[k,e,N][side]['rho'] if side in R[k,e,N] else -1) for e in E))
        r=[R[k,e,801] for e in (.3,.1,.01,1e-3,1e-4,1e-5,1e-6,1e-7,1e-8) if (k,e,801) in R]
        if r and side in r[-1]: x=r[-1][side];print('      last eps: v %.3f vK %.3f y/v %.3f r/v %.2g mu %.2g K %.3g/%.3g P %.4g M %.4g kappa %.4g kapend %.4g | kappa by eps'%(x['v'],r[-1]['vK'],x['y']/x['v'],x['r_v'],x['mu'],x['Kthere'],x['Kend'],x['P'],x['M'],x['kappa'],x['kapend']),' '.join('%.3g'%q[side]['kappa'] for q in r if side in q),'| P',' '.join('%.3g'%q[side]['P'] for q in r if side in q))
