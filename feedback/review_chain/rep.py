"""Author's code on selected rows: BARRIER crit.job (threshold, control), SIGN_D circle.run and core (threshold, control, seeds 16 and 8, n=5)."""
import sys,os; sys.dont_write_bytecode=True; H0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H0+'/../signD',H0+'/../barrier']
from crit import job; from core import *; from circle import run
for nm in ('path 1','css 0.3333333333'):
    for d,D in ((.05,.2),(.03,.1)): print(job((nm,d,D)),flush=True)
for nm,c in (('rough 16',1.0),('rough 8',.95),('css 0.8395104',.94),('css 0.8395104',1.2)):
    for d,D in ((.05,.13),(.035,.1)): v=V(make(nm,10.,d),0.,D); k=np.linalg.eigvals(v.square(v.mat(c))); print('kappa',nm,'c=%.2f d=%.3f'%(c,d),np.round(k[np.argsort(-abs(k))][:4],3),flush=True)
for nm in ('css 0.3333333333','path 1'): print(run(nm,.05,.13,8 if nm=='path 1' else 20),flush=True)
