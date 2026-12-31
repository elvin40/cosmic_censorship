"""classification of level-3 results of the finite-group runs"""
import json,glob,sys
import numpy as np
from collections import Counter
print('group | seeds | flat | not converged at level 1 or 2 | Kasner (rank 1) | rank 2 | rank 3 | rank 4 | min m2 | min merit of a nonflat unconverged run')
for f in sorted(glob.glob('runs/g_*.jsonl')):
    R=[json.loads(l) for l in open(f)]; C=Counter(); odd=[]; lo=9
    for r in R:
        if 'err' in r: C['err']+=1; continue
        a=r.get('amp2',r.get('amp1',r['amp0']))
        if 'm2' in r and r['m2']<3e-3 and a>1e-3:
            s=np.array(r['rank']); t=max(2e-2,30*r['m2']); k=int((s>t).sum()); C[k]+=1
            if k>1 or abs(r['X']-.1481)>1e-3: odd.append((r['seed'],k,'%.1e'%r['m2'],'%.1e'%r['f2'],'X=%.4f'%r['X'],['%.1e'%x for x in s]))
        elif r.get('m2',r.get('m1',r['m0']))<1e-2 and a<=1e-3: C['flat']+=1
        else: C['nc']+=1; lo=min(lo,r.get('m2',r.get('m1',r['m0'])))
    print(f[7:-6],len(R),C['flat'],C['nc'],C[1],C[2],C[3],C[4],'err',C['err'],'best unconverged %.2e'%lo)
    if len(sys.argv)>1: [print('     ',*o) for o in odd[:int(sys.argv[1])]]
