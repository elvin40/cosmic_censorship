import json,numpy as np
L=[json.loads(l) for l in open('indep.jsonl')];g=lambda k:np.array([o[k] for o in L])
for k in ('ind','plus','minus'): x=g(k);print(k,'n',len(x),'max of s_end for q=.1,.3,.6:',x.max(0),'min',x.min(0),'count > 1+2e-5:',(x>1+2e-5).sum(0))
x=np.c_[np.ones(len(L)),g('ind')];print('independent: largest increase between successive q:',np.diff(x,axis=1).max())
print('superadditivity: smallest W(h1,h2)-W(h1)-K2(h2) over rays:',g('super').min())
