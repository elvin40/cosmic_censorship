"""Fate of the two solutions that leave a zero-drift echoing solution along its LEADING direction (+-e*v1). No tuning. usage: branch.py state e1,e2   (EPS, DT, M from the environment)"""
import sys; sys.dont_write_bytecode=True; import edge as E, numpy as np
nm=sys.argv[1]
for ph in (0,.25,.5,.75):
    x0=E.start('mode:%s:%g:0:0'%(nm,ph)); z=np.load(E.D0+'/data/modes_%s_%g.npz'%(nm,ph)); v=E.mis(np.arcsinh(z['x']/.05),z['V'][:,0],k=5)(np.arcsinh(np.minimum(E.PAD*E.y,1.)/.05)); v*=np.sign(E.F((x0+1e-6*v)[:,None])[1].max()-E.F((x0-1e-6*v)[:,None])[1].max())
    es=[float(q) for q in sys.argv[2].split(',')]; X=np.stack([x0+s*e*v for e in es for s in (1,-1)],1); o,t=E.classify(X,14.); print(nm,'phase %.2f'%ph,' '.join('%+g: %s (t %.2f)'%(s*e,{1:'collapse',-1:'dispersal',0:'undecided'}[o[2*i+(s<0)]],t[2*i+(s<0)]) for i,e in enumerate(es) for s in (1,-1)),flush=True)
