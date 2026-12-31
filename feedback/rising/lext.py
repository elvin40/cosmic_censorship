from near4 import *
P={x['name']:x['rows'][-1] for x in map(json.loads,open('st/push.jsonl')) if x['rows']}
for n in ('L_33','T_31'): chk(n,pad(np.array(P[n]['u']),16),16)
