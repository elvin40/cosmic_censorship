"""NUMERICAL. Repeat the linear program with a finer verification grid (offset from the first), to see whether a rate above 0.6516 survives."""
import sys,os; sys.dont_write_bytecode=True; os.chdir('../next_interior'); sys.path.insert(0,'.')
from escape import *
ws=lambda n:np.tan(np.linspace(0,1,n)*np.pi/2*.9996+.0003)
P,Q=build(1.,24,np.r_[np.linspace(.02,.98,18),1-1e-9],ws(13),4,4); P2,Q2=build(1.,120,np.r_[np.linspace(.003,.99,90),1-1e-9],ws(41),4,4); g0=.77
for it in range(14):
    r=linprog(np.zeros(90),A_ub=np.concatenate([-P,Q+g0*P,P[:1]*0+P.mean(0)]),b_ub=np.concatenate([-.02*np.ones(len(P)),np.zeros(len(Q)),[1.]]),bounds=(-200,200),method='highs')
    if r.status: print('infeasible at',g0); g0-=.02; continue
    z=r.x; l=P2@z; q=-(Q2@z)/l; bad=np.where((q<g0-.004)|(l<.01))[0]; print(it,'g0 %.3f min l %.4f min rate %.4f violated %d of %d'%(g0,l.min(),q.min(),len(bad),len(l)),flush=True)
    if not len(bad): break
    bad=bad[np.argsort(q[bad])]; bad=np.unique(np.r_[bad[:200],bad[::max(1,len(bad)//300)]]); P,Q=np.r_[P,P2[bad]],np.r_[Q,Q2[bad]]
xt=np.linspace(.0051,.9993,157); P3,Q3=build(1.,203,xt,ws(53),4,4); l=P3@z; print('test on a different grid (%d points): min l %.4f min rate %.4f'%(len(l),l.min(),(-(Q3@z)/l).min()))
