"""Collocation Newton (second.py) from the end states of next.jsonl. coll2.py TARGET nt ne"""
import sys,os,json; A=sys.argv; D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D+'/../stable_naked'); sys.path.insert(0,'.'); from second import *
for l in open('../index/next.jsonl'):
    o=json.loads(l)
    if ''.join(map(str,o['w']))!=A[1] or not o['u']: continue
    H=[q for q in o['H'] if isinstance(q,list)]
    if H[-1][1]<1e-2: continue
    try:
        s,h,P,kp=sample(np.array(o['u']),int(A[2]),int(A[3]),11); 
        import io,contextlib
        with contextlib.redirect_stdout(io.StringIO()): h,P,kp,st=newton(s,h,P,kp,it=22)
        a,am,fl,mu=cone(s,h,P,kp); ok=st<1e-8 and np.ptp(h[:,0])>.5; print(A[1],o['k'],'start P %.3f'%H[-1][2],'CONVERGED' if ok else 'no','P %.5f k %.5f <a> %.5f e %.3f'%(P,kp,am,am/(1-am)),'step %.1e'%st,'tails %.0e %.0e'%s.tails(h),flush=True)
        if ok: np.savez('../index/sol/%s_%d.npz'%(A[1],o['k']),h=h,P=P,kap=kp,W=s.W,x=s.x,ne=int(A[3]),k=11)
    except Exception as e: print(A[1],o['k'],repr(e)[:80],flush=True)
