"""4.2 needs only m>kappa (not m>1). Test at K=1/3, kappa=1/2: m=0.7, 0.9 must decay (rate K-qm), m=0.4 must grow."""
import sys,os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../ss_exterior')); sys.path.insert(0,'.')
from perturb_ext import *
k,q,sm,bg=background('0.33333333333333333333333333333333333333333333333333')
for m in (.4,.7,.9):
    t,h=evolve(k,q,sm,bg,1e-2,m,T=16); print('m',m,'predicted rate %.3f'%(1/3-q*m),[x[1][6:] for x in h if isinstance(x[1],str)][::2],flush=True)
