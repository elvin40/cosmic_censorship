"""Scale-invariant quartic problem (a->0, only the part K0 of KK): Y=r y0. Y(0)>=0 needed: coefficients of ne,nw (limit kappa*E) >=0."""
from lev import *
order=lambda a:sum(sm[c]*a[VN.index(c)] for c in VN[1:])
def pure0(cap=3,drop='',H=None,bound=None):
    C=Cert(H or gens());L=Lin();c=cp.Variable((1,1));L.c(mul(be2,KK[0]),0);L.v(mul(be2,kap),0,c,0,-1)
    M=[a for a in quart if order(a)>=1 and not any(a[VN.index(z)] for z in drop)];y=cp.Variable((len(M),1))
    for i,a in enumerate(M):
        L.v(add(flow({a:1.}),{a:-1.}),0,y,i)
        if order(a)==1: C.cons.append(y[i,0]>=0)
    if bound: C.cons.append(cp.abs(y)<=bound)
    C.S4(L,0,0);C.cons.append(L.close());return C,c,M,y
if __name__=='__main__':
    for drop,bound in(('',None),('R',20),('Rw',20)):
        C,c,M,y=pure0(3,drop,None,bound);print('pure level 0, drop',drop,'bound',bound,solve(C.cons,c),flush=True)
        if y.value is not None: print({''.join(VN[i]*x for i,x in enumerate(a)):round(float(v),3) for a,v in zip(M,y.value[:,0]) if abs(v)>2e-2})
