"""Newton in the collocation of second.py from the starts of next.py. coll.py TARGET k0 k1 nt ne -> sol/TARGET_k.npz if converged"""
import sys; A=sys.argv; from importlib import import_module; nx=import_module('next'); from second import *
t=tuple(int(c) for c in A[1]); nt,ne=int(A[4]),int(A[5])
for k in range(int(A[2]),int(A[3])):
    r=np.random.default_rng([k,*t]); u=nx.start(t,r,16)
    try:
        s,h,P,kp=sample(u,nt,ne,11); print(t,k,'start P %.3f k %.3f'%(P,kp),flush=True); h,P,kp,st=newton(s,h,P,kp,it=25); a,am,fl,mu=cone(s,h,P,kp)
        ok=st<1e-8 and np.ptp(h[:,0])>.5; print(t,k,'CONVERGED' if ok else 'no','P %.5f k %.5f <a> %.5f e %.3f tails'%(P,kp,am,am/(1-am)),s.tails(h),flush=True)
        if ok: np.savez('../index/sol/%s_%d.npz'%(A[1],k),h=h,P=P,kap=kp,W=s.W,x=s.x)
    except Exception as e: print(t,k,repr(e)[:80],flush=True)
