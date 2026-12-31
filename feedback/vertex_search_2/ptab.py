import json,sys
from collections import defaultdict
for f in sys.argv[1:]:
    D=defaultdict(list)
    for l in open(f): r=json.loads(l); D[(r['key'][0],r['key'][1],r['key'][2])].append(r)
    print(f)
    for k in sorted(D): c=[r for r in D[k] if len(r['m'])==3]; b=min(c,key=lambda r:r['m'][2]) if c else None; print(k,'seeds',len(D[k]),'complete',len(c),'smallest',['%.1e'%x for x in b['m']] if b else '-','amp %.1e'%b['amp'] if b and 'amp' in b else '')
