"""Margins of all hypotheses with (K1'). usage: LAB=6 N0=.. marg1.py name:ref   (g=3, beta=.5, w0=.05). Also the largest surplus mu/w0 with which (J1)-(J3), (K1')-(K4) still close."""
from margins import *
g,beta,w0=3.,.5,.05
for a in sys.argv[1:]:
    nm,ref=a.split(':'); o=G(nm,g,float(ref),START,gam=GAM); q=KR(o); n=o.n; F=o.F; do,dc=defect(o,beta,w0); lamg=np.log(F['m'][n,-1]/F['m'][0,-1])/o.H+o.lam
    run=lambda **k:widths(o,q,w0,beta=beta,**k); f=lambda r:'%.5f %.5f %.4f'%(r['out']+do,r['cor']+dc,r['rate']-o.lam+lamg) if r['ok'] else 'unbounded'
    r=run(); ok=lambda r:r['ok'] and r['out']+do<1 and r['cor']+dc<1 and r['rate']-o.lam+lamg>1
    lo,hi=0.,1.
    for _ in range(12):
        m=(lo+hi)/2; lo,hi=(m,hi) if ok(run(mu=m)) else (lo,m)
    K0=abs(q.Kc[:,:q.N0]).sum(1); ell=1+np.maximum(0,-np.log(np.maximum(np.arange(n+1)*o.dt,1e-300)))
    mm=min((F['m'][j,o.I[j]:]/F['m'][j,-1]).min() for j in range(n+1)); k,dv=shiftdist(o)
    print('%-7s N0 %d n %d | (K3) (K2) rate: K1prime %s | grid value at t0 (old) %s | K0 x2 on first 10 steps %s | return defects %.4f %.4f | largest width/w0 %.2f | largest surplus mu/w0 %.4f | sup K0/ell %.3f, B(0)/B_i %.4f | min m* %.3f | V: %d sign changes, distance %.3g'%(a,q.N0,n,f(r),f(run(sing=False)),f(run(boost=2.)),do,dc,r['mx'][:,0].max(),lo,(K0/ell)[1:].max(),F['B'][0,o.lo[0]]/F['B'][0,o.I[0]],mm,k,dv),flush=True)
