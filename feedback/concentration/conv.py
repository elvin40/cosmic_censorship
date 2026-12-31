"""checks: (1) coarse grid of the slice search halved, (2) move set enlarged/reduced, (3) identity mu-|J| = (|phi_n|-|phi_s|)^2 against ref fields via mass equation"""
from main import *
import crit_lib as cl
R,f=FAM['one pulse'];v,vp=clus(R,1601,3.0043687798489462,.1*1e-4**.23*3.0043687798489462);s=thr(v,vp,f(v))
for st in(8,4,2):
    F=run(v,vp,s*(1+1e-4)*f(v),st=st);H=F['H'];ib=np.zeros_like(F['act']);ib[:min(F['iT'],H)]=1
    print('st',st,'iT u=%.4f'%F['v'][F['iT']],'before',f9(schoen_yau(F,F['act']&ib)[:3]),'regular',f9(schoen_yau(F,F['reg'])[:3]),flush=True)
    if st==4:
        for mx in(4,20):
            cl.MV=np.array([(a,b) for a in range(1,mx) for b in range(1,mx) if gcd(a,b)==1]);print('  moves <',mx,f9(schoen_yau(F,F['act']&ib)[:3]),flush=True)
        cl.MV=MV
        i=60;j=np.arange(i+20,min(i+120,int(F['act'][i].sum())+i-2));mv=(F['m'][i,j+1]-F['m'][i,j-1])/2;q=(F['r']*F['pv'])[i,j]**2/2/F['k'][i,j];print('  mass equation 2 m_v = r^2 phi_v^2/k: max rel error',np.nanmax(abs(mv-q))/q.max())
