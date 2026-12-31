from mid import *
import mid
sys.path[:0]=[FB+'redshift',FB+'review_scan'];import dn
S=[(r['sd'],[o for o in r['o'] if o[1]]) for r in map(json.loads,open('mid.jsonl')) if 'o' in r];S=[s for s in S if s[1]];print(S)
R=[c for c in map(json.loads,open('confirm.jsonl')) for m in c[4] if m[2]<0 or m[3]<0];print('red flagged',len(R),[(c[0],c[1:3],c[4]) for c in R])
for c in R[:12]:
    for N in (300,600): r=job((c[0],N));print('same pair, core.py',c[0],N,'min q1 %.4f min q2 %.4f'%(min(o[2] for o in r['o'][:8]),min(o[4] for o in r['o'][:8])),flush=True)
