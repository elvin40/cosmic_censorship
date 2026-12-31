import json,collections
R=[json.loads(l) for l in open('fin.jsonl')];print('errors',[(r['key'],r.get('error',r.get('code'))) for r in R if 'error' in r or r.get('code')][:12]);R=[r for r in R if 'rho' in r and not r['code']]
G=collections.defaultdict(list)
for r in R: z=r['z'];G[(r['t'],)+((z[4],) if r['t']=='mid' else (z[2],z[3]))+(z[-1],)].append(r)
for g in sorted(G,key=str):
    T=sorted(G[g],key=lambda r:-r['rho']);print(g,len(T),'median %.1e'%T[len(T)//2]['rho'],'max on v<=vK %.3g'%max(r['rhob'] for r in T),'lowest end value/scale %.1e'%min(r['endmin'] for r in T),'| '+'; '.join('%s %.4g (v %.2f y %.2f vK %.2f end %.2g K %.2g)'%(','.join(map(str,r['z'][1:4])),r['rho'],r['v'],r['y'],r['vK'],r['end'],r['K']) for r in T[:3]))
