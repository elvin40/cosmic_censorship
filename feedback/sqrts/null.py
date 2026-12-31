import sdp4,numpy as np
from sdp4 import *
s,e,v_,X=solve()
F=['tg','ga','J','1']
def nm(x): return '+'.join('%s*(%s)'%(F[i],','.join('%g %s'%(c,name(q) or '1') for q,c in x[0][i].items())) for i in range(4) if x[0][i])+(' r' if x[1] else '')
for c in ('D','A','B'):
    for g_,z,B,k_ in rows(c)[0]:
        Y=X[c,g_][0].value;w,W=np.linalg.eigh(Y);n_=[i for i in range(len(w)) if w[i]<1e-5]
        for i in n_: print(c,g_,'%.1e'%w[i],' | '.join('%.2f %s'%(W[j,i],nm(B[j])) for j in np.argsort(-abs(W[:,i]))[:6] if abs(W[j,i])>.05))
        if n_: print('   next eig %.1e'%w[len(n_)] if len(n_)<len(w) else '')
