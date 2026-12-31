"""Scan of the midpoint weight a for the targets lam(V,V) and r(Y,V) on the pairs that failed."""
from interp2 import *
def j(a): r=job1(a);return a,None if r is None else (min(d[0] for d in r[3][:-1] if abs(d[1])>1e-6) if any(abs(d[1])>1e-6 for d in r[3][:-1]) else 0,r[3][-1][0],r[2])
if __name__=='__main__':
    S=range(0,120)
    with get_context('fork').Pool(4) as P:
        r=P.map(j,[(s,201,a) for a in (.6,.7,.8,.9,1.) for s in S])
    for a in (.6,.7,.8,.9,1.):
        w=[(q[1][1],q[0][0],q[1][2]) for q in r if q[1] and q[0][2]==a];u=[(q[1][0],q[0][0]) for q in r if q[1] and q[0][2]==a];print('a',a,'lam(V,V): worst',[(round(float(z[0]),4),z[1],list(map(float,z[2]))) for z in sorted(w)[:4]],'| r targets with total>1e-6: worst',[(round(float(z[0]),5),z[1]) for z in sorted(u)[:4]],flush=True)
