"""feasibility of single levels r^0 (large s) and of the quartic problem without the sextic bound"""
import sys,time,cvxpy as cp,numpy as np
from store import *
def solve(cons,c,cap=3,tl=120):
    pr=cp.Problem(cp.Maximize(c[0,0]),cons+[c<=cap,c>=-50])
    try: pr.solve(solver=cp.CLARABEL,max_iter=150,time_limit=tl)
    except Exception as ex: return 'fail',None
    return pr.status,None if c.value is None else float(c.value[0,0])
def level0(low,bnd=True):
    C=Cert(gens());L=Lin();c=cp.Variable((1,1));L.c(mul(be2,KK[0]),0);L.v(mul(be2,kap),0,c,0,-1)
    M=[a for a in quart if allowed(0,a) or a in(mono('ne'),mono('nw'))];y=cp.Variable((len(M),1))
    for i,a in enumerate(M):
        L.v(add(flow({a:1.}),{a:-1.}),0,y,i)
        if not allowed(0,a): C.cons.append(y[i,0]>=0)
    if low:
        LL=Lin()
        for i,a in enumerate(M): LL.v({a:1.},0,y,i)
        for p,v,i in C.S2(): LL.v(mul(kap,p),0,v,i)
        C.S4(LL,0,0);C.cons.append(LL.close())
    C.S4(L,0,0);C.cons.append(L.close());return C,c,M,y
def quartic():
    C=Cert(gens());L=Lin();c=cp.Variable((1,1))
    for i,x in enumerate((1,2,1)):
        for l in range(3): L.c(mul(be2,KK[l]),l+i,x)
        L.v(mul(be2,kap),i,c,0,-x)
    for l in range(3):
        M=[a for a in quart if allowed(l,a) or (l==0 and a in(mono('ne'),mono('nw')))or(l==1 and a in(mono('ee'),mono('ew'),mono('ww'),mono('nR')))];y=cp.Variable((len(M),1))
        for i,a in enumerate(M):
            f=flow({a:1.});L.v(add(f,{a:-(l+1.)}),l,y,i);f2=add(f,{a:-float(l)})
            if f2: L.v(f2,l+1,y,i)
            if not allowed(l,a): C.cons.append(y[i,0]>=0)
    C.S4(L,0,4);C.cons.append(L.close());return C,c
if __name__=='__main__':
    for low in(0,1):
        C,c,M,y=level0(low);print('level0 low',low,solve(C.cons,c),flush=True)
        if y.value is not None: print({''.join(VN[i]*x for i,x in enumerate(a)):round(float(v),3) for a,v in zip(M,y.value[:,0]) if abs(v)>2e-2})
    C,c=quartic();print('quartic',solve(C.cons,c),flush=True)
