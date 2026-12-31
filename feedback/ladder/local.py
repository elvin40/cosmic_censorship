"""growing modes on C: gauge-invariant along C is delta(a) at fixed phi-phase? here: l-type quantity dl = delta log(1+a) minus the change made by a time shift is not removed; we use delta F' via the invariant I = da - a_t*(dF/F_t) near the plateau (removes a relabeling of t). prints local growth rate of e^{zt} I(t)"""
from full import *; import sys,glob
np.set_printoptions(precision=2,suppress=True,linewidth=230)
f=sys.argv[1]; s,h,H=load(f+'.npz'); q=s.cone(h,H); t=s.t(H); a=q['a']; 
o=np.argsort(np.arange(s.nt)); print('t   ',t[::s.nt//20]); print('a   ',a[::s.nt//20])
for m in sorted(glob.glob('mode_%s_*.npy'%f),reverse=True):
    z=float(m[:-4].split('_')[-1]); d=np.load(m).astype(float); d/=abs(d).max(); e=1e-5; p,n=s.cone(h+e*d,H),s.cone(h-e*d,H); da=(p['a']-n['a'])/2/e; dph=((h+e*d)@s.AC-(h-e*d)@s.AC)/2/e
    # perturbation grows as e^{zt}: at fixed t. relabel t->t+eps(t): use phi on C as clock where |F|~1
    F=q['F']; at=(s.De@a)/H; I=da-at*dph/F; r=z+(s.Dt@I)/H/I; print('z %.3f'%z,'local rate',np.clip(r[::s.nt//20],-99,99)); print('        I',I[::s.nt//20]*100)
