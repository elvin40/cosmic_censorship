"""swings of the central field per monotone piece, and period, for the stored solutions"""
import sys; sys.dont_write_bytecode=True; import tori as t, numpy as np
for nm in ('s1B','s2B','s3B','s4C','s5B','d21B','d31B','d41B','d51B','d61B','d32B'):
    f=nm if nm[:2]!='s1' else '../../center_tools/st/'+nm; s,h,H=t.solver.load(t.F+'/cone_long_period/st/'+f); z=np.load(t.F+'/cone_long_period/st/'+f+'.npz'); sg=float(z['sg']); c0=float(z['c0']) if 'c0' in z.files and np.isfinite(z['c0']) else 0.; k=np.linspace(0,1,4001)[:-1]; v=s.at(h,k)[:,0]; v=np.r_[v,sg*v+(c0 if sg>0 else 0)]; v=np.r_[v,(v+c0*2) if sg>0 else v]; q=np.where((v[1:-1]-v[:-2])*(v[2:]-v[1:-1])<0)[0]+1; print(nm,'full period %.4f'%(H*(2 if sg<0 else 1)),'c0 %.4f'%c0,'swings',np.round(abs(np.diff(v[q])),4))
