from modes import *
from smooth_members import fld
from scipy.integrate import solve_ivp
for cT,Ns in ((-.2176353313,(40,55)),(-12.78852672,(60,80)),(-336.0417595,(80,100)),(-8628.404371,(100,120))):
    for N in Ns:
      for Xf in (1.15,1.3):
        try:
            p,k,o,d,r=solve(cT,N,Xf)
        except Exception as e: print(cT,N,Xf,e); continue
        x,D,I=o; g,gt,V,q=metric(p,k,o); w=C.chebfit  # value at outer node
        z=x[-1]/gt[-1]; ze=2*z/(1+2*z); e1=lambda s,v:v[0]-1e-4; e2=lambda s,v:1-v[1]-1e-9; e1.terminal=e2.terminal=True
        s=solve_ivp(fld,[0,80],[gt[-1]/g[-1],ze,x[-1]*q[-1]],rtol=1e-11,atol=1e-13,events=[e1,e2],method='DOP853')
        print('cT %.6g N %d X/xc %.2f step %.0e zeta_X %.4f | y_end %.6f y_max %.4f zeta_end %.8f'%(cT,N,Xf,d,ze,s.y[0,-1],s.y[0].max(),s.y[1,-1]),'naked' if len(s.t_events[1]) else 'trapped',flush=True)
