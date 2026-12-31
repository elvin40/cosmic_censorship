import sys,adv,numpy as np
for a in sys.argv[2:]:
    b,m,f,s=a.split(',');c=np.load('best/%s_%s_%s_%s.npy'%(b,m,f,s))
    for N in map(int,sys.argv[1].split(',')): print(a,N,'%.4g @(%.3g,%.3g) S/(v-y) %.2e K %.2g'%adv.val(c,b,m,float(f),N,1),flush=True)
