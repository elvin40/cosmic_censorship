"""Exact transition (k0^2=1/3): on C, z=tanh(2 k0 q), theta_C=-(sqrt3 z+1)/(sqrt3+z) (times the old sign: +1 before), lam=ds/dt=(1+k0)/(1-k0 z). Test of lam(theta_C) on the stored solutions between front arrival and core."""
from slow import *
k0=3**-.5
for nm in sys.argv[1:]:
    h=Hp(nm,K); s=Slow(h); o=[]
    for k in range(s.k0+2,s.k1+1):
        f=h.F[k]; e=np.sign(f['hx'][0]); tc=np.clip(e*f['th'][-1],-1,1); z=-(1+3**.5*tc)/(3**.5+tc); o.append((h.tau[k],tc,s.lam[k-s.k0],(1+k0)/(1-k0*np.clip(z,-1,1))))
    o=np.array(o); j=[np.argmin(abs(o[:,1]-q)) for q in (.9,.5,0,-.5,-.9,-.98)]; print(nm,'largest relative error of lam %.4f'%abs(o[:,3]/o[:,2]-1).max(),'| theta_C: lam measured / exact transition:',' '.join('%.2f: %.3f/%.3f'%(o[i,1],o[i,2],o[i,3]) for i in j),flush=True)
