import json,sys,numpy as np
R=[json.loads(l) for l in open('mid.jsonl')];E=[r for r in R if 'err' in r];R=[r for r in R if 'o' in r];print('pairs',len(R),'errors',len(E),{e['err'] for e in E});T=[(r['T'],r['sd'],r['N'],r['f']) for r in R];print('threshold factor of midpoint, smallest',sorted(T)[:6])
O=[(t,r['sd'],r['N'],r['f']) for r in R for t in r['o']];print('midpoints',len(O),'collapsing midpoints',sum(t[0][1] for t in O))
for nm in sorted({t[0][0] for t in O}):
    S=[t for t in O if t[0][0]==nm and t[0][1]==0];a=min(S,key=lambda t:t[0][2]);b=min(S,key=lambda t:t[0][4]);print(nm,len(S),'min gapK/gapK2 %.4f'%a[0][2],a[1:],'| min conc %.4f'%b[0][4],b[1:],'| below 1: %d, below 0: %d, conc below 0: %d'%(sum(t[0][2]<1 for t in S),sum(t[0][2]<0 for t in S),sum(t[0][4]<0 for t in S)))
