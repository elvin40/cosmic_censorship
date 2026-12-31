import json
R=[json.loads(l) for l in open('finopt.jsonl')]
for tg in 'XML':
    S=[r for r in R if r['tg']==tg and all(r['chk'])];S.sort(key=lambda r:max(c[tg][0] for c in r['chk']));print(tg,len(S))
    for r in S[:5]: print(' LR',r['LR'],'s %.3g'%abs(r['q'][0]),'f(241) %.5g'%r['f'],[(tg+'=%.6g @(%.3g,%.3g)'%tuple(c[tg]),'X %.5g'%c['X'][0],'M %.4g'%c['M'][0],'wmax %.3g'%c['wmax'],'cerr %.1e'%c['cerr']) for c in r['chk']])
print('min over all runs, larger of two grids: X',min(max(c['X'][0] for c in r['chk']) for r in R if all(r['chk'])),'M',min(max(c['M'][0] for c in r['chk']) for r in R if all(r['chk'])),'smallest gu',min(min(c['gu'][0] for c in r['chk']) for r in R if all(r['chk'])),'smallest L',min(min(c['L'][0] for c in r['chk']) for r in R if all(r['chk'])))
