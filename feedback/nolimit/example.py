"""Example of NOLIMIT.md 4.6: L(y;V)=eta*(1+eps*sum_m chi(log2(1/eta)-m) sin(2 pi A 2^m y)), eta=V-y. Checks: dL/dV at fixed y >= 1/2, every history non-monotone, bounded slope."""
import numpy as np
eps,A=.02,64
chi=lambda x:np.where(abs(x)<1,np.cos(np.pi*x/2)**2,0.)          # sum over integer shifts = 1
def L(y,V):
    e=V-y;x=-np.log2(e);m0=np.floor(x);return e*(1+eps*sum(chi(x-m)*np.sin(2*np.pi*A*2.**m*y) for m in (m0,m0+1)))
rng=np.random.default_rng(0);V=rng.uniform(.5,1,2000)[:,None];l=np.linspace(2,14,24001)[None];e=2.**-l;y=V-e;h=e*1e-5
dV=(L(y,V+h)-L(y,V-h))/(2*h);k=-np.log(L(y,V));S=np.gradient(k,l[0]*np.log(2),axis=1)
print('min,max dL/dV',dV.min(),dV.max(),'| slope of K per unit log 1/eta: min',S.min(),'max',S.max())
w=S.reshape(2000,-1)[:,:24000].reshape(2000,12,2000).min(2);print('largest over V and factor-2 blocks of the smallest slope (must be <0)',w.max());assert dV.min()>.5 and w.max()<0
