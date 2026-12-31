"""Upper end with (T) replaced by min((T), optimal control value of Section 3.4). NUMERICAL (the control value has an error of about 1-2 %, so it is multiplied by 1.02)."""
import upper;from upper import *;from ctrl import solve
ps=(1.1,1.15,1.2,1.3,1.4,1.5,1.7);sg=np.arange(126)*.04;Gs={p:solve(p,5.,161,81,.04,5.,8.,6.,50)[0] for p in ps};vv=(np.arange(20)+.5)/20
Qs=np.geomspace(.59,200,60);B=np.array([min((p*c+np.interp(np.log((Q+vv)/c),sg,Gs[p]).mean()) for p in ps for c in np.geomspace(.05,Q,60) if np.log((Q+1)/c)<=5) for Q in Qs])*1.02
tt=Qs/(1+Qs);old=upper.etac
upper.etac=lambda t:np.minimum(old(t),np.interp(t,tt,B/(1+Qs),right=9.))
for n in P:
    for inner in (False,True):
        q=upper.run(n,45.,1.02,inner);ok=q[:,1]>=1.002;f=np.flatnonzero(np.diff(np.r_[0,ok.astype(int),0]));print(n,'inner regular' if inner else 'no inner',[(round(float(q[a,0]),3),round(float(q[b-1,0])*1.02,1)) for a,b in zip(f[::2],f[1::2])],'max %.3f'%q[:,1].max(),flush=True)
