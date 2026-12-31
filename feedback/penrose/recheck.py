"""Final solver on every saved optimum of search.py and ratio.py."""
import json,glob,numpy as np
from search import evaluate
from ratio import phys
for f in sorted(glob.glob('runs/*.json')):
    d=json.load(open(f))
    if 'failed' in d: continue
    if 'u' in d: u=np.array(d['u']); a=(phys(u),np.exp(u[0]),np.exp(u[1]))
    else: a=(np.array(d['v']),d['mu1'],d['mu2'])
    o=[evaluate(*a,n,h,True) for n,h in ((32,36),(44,48),(56,60))]
    print(f[5:-5],[e and '%s %.6f R %.4f'%(e['kind'][:3],e['margin'],e['margin']*e['A']/min(e['areas'])) for e in o],'J/M2 %.3f A/8piJ %.2f'%(o[-1]['J']/o[-1]['M']**2,o[-1]['branch']) if o[-1] else '',flush=True)
