import json
R=[json.loads(l) for l in open('radius.jsonl')];print('errors',[(r['key'],r['error'][:60]) for r in R if 'error' in r][:10]);R={(r['line'],r['eps'],r['N']):r for r in R if 'line' in r}
print('min kappa_r over all',min(r['krmin'] for r in R.values()))
for e in (.2,.05,.01,1e-3,1e-4,1e-6):
    for s in 'ba':
        T=sorted([(r[s]['rho'],k[0],k[2],r[s]) for k,r in R.items() if k[1]==e and s in r],key=lambda t:-t[0]);seen=[]
        print('eps',e,'side',s,len(T))
        for x,k,N,q in T:
            if k in seen: continue
            seen.append(k)
            if len(seen)>4: break
            print('    %-20s'%k,' '.join('%d: %.4g'%(M,R[k,e,M][s]['rho']) for M in (301,601,1201) if (k,e,M) in R),'v %.3f vK %.3f r/v %.3f mu %.3g K %.3g/%.3g P %.3g kr %.3g ky %.3g rho_y %.3g'%(q['v'],R[k,e,N]['vK'],q['r_v'],q['mu'],q['K'],q['Kend'],q['P'],q['kr'],q['ky'],q['rho_y']))
