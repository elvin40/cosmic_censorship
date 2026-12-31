"""Claims 6 and 7. F(0) by two codes (review_k/modef.py and kss.py) against g0'(inf) from css.py; exact K=1/3 finite part; F(-1),F(-K)."""
import sys; sys.path[:0]=['../review_k','../../k_selfsimilar']; sys.dont_write_bytecode=True
import numpy as np, mpmath as mp
from css import *
import modef
from kss import Background,D
print('K | F(0) modef (two cutoffs) | q D(0) kss | g0\'(inf)G^2 = integral | ratio q D(0)/(K g0\'(inf)) | F(-1) modef')
for K in map(float,sys.argv[1:]):
    xi,g,gp,I,G,a,w=g0(K); q=1-K; d=D(Background(K),[1e-7,1e-3]).real; m=[]; 
    for te in (1e-5,1e-6): m.append(modef.run(K,1e-7,te=te)['F'] if K<.34 else float('nan'))
    print('%.5f | %s | %+.5f | %+.4e %+.4e | %+.4f | %+.4e'%(K,np.round(m,5),q*d[0],gp[-1]*G[-1]**2,I[-1],q*d[0]/(K*gp[-1]),modef.run(K,-1.)['F'] if K<.34 else np.nan),flush=True)
