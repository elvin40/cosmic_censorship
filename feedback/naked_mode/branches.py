"""Real zeros of gamma (background-regular modes) just below, at, and just above the smooth interiors; the exceptional rate 1-K."""
import json,numpy as np
from evans import gamma,params
from modes_near_third import zeros
Z=json.load(open('../counting/smooth_zeros.json'))
for n in range(4):
    K0=1/3 if n==0 else float(Z[str(n)])
    for d in (-1e-3,1e-3):
        c,z,res=zeros(K0+d); print(n,'K_n%+.0e = %.6f, 1-K = %.6f, c = %+.3e, zeros'%(d,K0+d,1-K0-d,c),['%.5f'%a for a in z],'mismatch %.0e'%res,flush=True)
