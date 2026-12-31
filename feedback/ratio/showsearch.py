import json
T=[json.loads(l) for l in open('search.jsonl')];f=lambda x:x if isinstance(x,dict) else dict(rho=-1)
for r in sorted(T,key=lambda r:(r['side'],r['k0'],-f(r['1601'])['rho'])):
    q=f(r['1601']);print('%-14s search %.4f | 401: %.4f 801: %.4f 1601: %.4f'%(r['key'],r['search'],f(r['401'])['rho'],f(r['801'])['rho'],q['rho']),'| v %.3f y %.3f vK %.3f r/v %.3f mu %.2g K %.3g/%.3g P %.3g kappa %.3g min kappa/K %.4f eps %.4f'%tuple(q[k] for k in ('v','y','vK','r_v','mu','K','Kend','P','kappa','kKmin','eps')) if 'v' in q else '')
