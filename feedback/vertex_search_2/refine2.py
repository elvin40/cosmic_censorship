"""refine selected finite-group results to degree 12 and 14 (level-3 degree 10)"""
import importlib.util,sys
from pins import *
def go(tag,group,sd,degs=(12,14)):
    S=Solver(Cub(10,group)); u=np.load(f'runs/sol/{tag}_{sd}.npy'); print(tag,sd,'deg 10 m %.1e fine %.1e X %.4f'%(S.merit(u),S.fine(u),center(S,u)[0]/16),end=' | ')
    for n in degs:
        T=Solver(Cub(n,group)); v,H=T.newton(lift(S,T,u),it=30); print('deg %d m %.1e fine %.1e X %.4f rank'%(n,H[-1],T.fine(v),center(T,v)[0]/16),['%.1e'%x for x in rank(T,v)],'amp %.3f'%rms(T,v),end=' | ',flush=True); S,u=T,v
    print()
for a in sys.argv[1:]: g,s=a.split(':'); go('g_'+g,g,int(s))
