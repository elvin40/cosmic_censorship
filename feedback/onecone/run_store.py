import sys,time,json,cvxpy as cp,numpy as np,store as S
k0=float(sys.argv[1]);t0=time.time();C,c,ys=S.build(k0);pr=cp.Problem(cp.Maximize(c[0,0]),C.cons+[c<=3])
try: pr.solve(solver=cp.CLARABEL,verbose=True,max_iter=150,time_limit=250.)
except Exception as ex: print(ex)
print('RESULT k0',k0,pr.status,'c',None if c.value is None else float(c.value[0,0]),'%.0fs'%(time.time()-t0))
if c.value is not None:
    for l,(M,y) in enumerate(ys): print('y%d'%l,{''.join(S.VN[i]*x for i,x in enumerate(a)):round(float(v),3) for a,v in zip(M,y.value[:,0]) if abs(v)>1e-2})
