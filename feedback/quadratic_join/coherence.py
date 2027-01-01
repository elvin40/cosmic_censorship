"""Diagnosis: largest cosine C over all multiplication weights between the arriving direction v and the accepted functional b, over the half period, and where the measure |b v| lies. usage: coherence.py K names"""
from base import *
for nm in sys.argv[2:]:
    s=Hp(nm,int(sys.argv[1])); np.savez(os.environ['CACHE']+'/prof_%s.npz'%nm,x=s.x,Q=s.b.Q,tau=s.tau,B=np.array(s.B),v=np.array(s.v),rc=[f['rc'] for f in s.F],th=np.array([f['th'] for f in s.F]),Vx=np.array([f['Vx'] for f in s.F]),hx=np.array([f['hx'] for f in s.F]))
    print(nm,'H %.3f'%s.R.H,flush=True)
    for k in range(0,s.K+1,2):
        f=s.F[k]; C,z=s.coh(k,s.v[k]); m=s.B[k]*z; X=s.x/f['rc']; a=abs(m); a/=a.sum(); zz=zero(s.b,f)/f['rc']; c=np.cumsum(a); q=[X[np.searchsorted(c,t)] for t in (.1,.5,.9)]; n=-m[m*np.sign(m.sum())<0]; neg=m*np.sign(m.sum())<0; Xn=X[neg]@a[neg]/max(a[neg].sum(),1e-300)
        print('  tau %+6.2f zero/rc %6.2f 1/rc %7.1f | C %.3f | |bv| quantiles X %.2f %.2f %.2f | negative part: mean X %.2f | C(h_x) %.3f'%(s.tau[k],zz,1/f['rc'],C,*q,Xn,s.coh(k,f['hx'])[0]),flush=True)
