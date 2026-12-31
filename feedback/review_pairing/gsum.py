import json,collections
R=[json.loads(l) for l in open('gauge.jsonl')];print('rows',len(R),'errors',collections.Counter(r['err'] for r in R if 'err' in r));R=[r for r in R if 'o' in r]
for N in (300,600):
    for f in ('echo2','echo1','late','brown','logV'):
        S=[r for r in R if r['N']==N and r['fam']==f]
        if S:
            print(N,f,len(S),end=' ')
            for k in range(5):
                m=min(S,key=lambda r:r['o'][k][1]);print('eps %g: %.4g (sd %d)'%(m['o'][k][0],m['o'][k][1],m['sd']),end=' ')
            print()
