"""Y = sum_l r^(l+1) y_l, polynomial in r. Quartic part and sextic part. See ONECONE.md."""
import sys,json
from lev import *
from lev0 import order
g0val={'J':1,'b':.5,'m':1/3,'t':.5,'q':1/3}      # leading coefficients at s->0 for constant gamma
def limcons(M,y,l):
    """finite limits at s=0 must be >=0: group monomials with order l+1 by the future factors"""
    G=defaultdict(list)
    for i,a in enumerate(M):
        if order(a)==l+1:
            fut=tuple(a[VN.index(z)] for z in 'enRw');G[fut].append((i,float(np.prod([g0val[z]**a[VN.index(z)] for z in 'Jbmtq']))))
    return [sum(y[i,0]*c for i,c in v)>=0 for v in G.values()]
def build(k0=None,taus=(0,1),levels=3,drop='',cfix=None,gensA=(1.8,3.),cap=None):
    H=[h for h in gens(gensA) if not any(a[VN.index(z)] for a in h for z in drop)]
    C=Cert(H);L=Lin();c=cp.Variable((1,1))
    for l in range(3): L.c(mul(be2,KK[l]),l)
    L.v(mul(be2,kap),0,c,0,-1.)
    ys=[]
    for l in range(levels):
        M=[a for a in quart if order(a)>=l+1 and not any(a[VN.index(z)] for z in drop)];y=cp.Variable((len(M),1));ys.append((M,y))
        for i,a in enumerate(M): L.v(add(flow({a:1.}),{a:-(l+1.)}),l,y,i)
        C.cons+=limcons(M,y,l)
        if cap: C.cons.append(cp.abs(y)<=cap)
    if k0 is not None:
        # sextic: be2*(1+r)*r*(y0+r y1+r^2 y2) = be2*sum_l r^(l+1) (y_l+y_{l-1}); require y_l+y_{l-1} >= -kappa tau_l ; quartic gets -k0 be2 r^(l+1) tau_l
        for l in range(levels+1):
            LL=Lin()
            for j in (l,l-1):
                if 0<=j<levels:
                    M,y=ys[j]
                    for i,a in enumerate(M): LL.v({a:1.},0,y,i)
            if l in taus:
                for p,v,i in C.S2('tau%d '%l): LL.v(mul(kap,p),0,v,i);L.v(mul(be2,p),l+1,v,i,-k0)
            C.S4(LL,0,0);C.cons.append(LL.close())
    C.S4(L,0,2 if levels==3 else levels-1);C.cons.append(L.close());return C,c,ys
def show(ys,tol=2e-2):
    for l,(M,y) in enumerate(ys):
        if y.value is not None: print(' y%d'%l,{''.join(VN[i]*x for i,x in enumerate(a)):round(float(v),3) for a,v in zip(M,y.value[:,0]) if abs(v)>tol})
if __name__=='__main__':
    k=None if sys.argv[1]=='q' else float(sys.argv[1]);drop=sys.argv[2] if len(sys.argv)>2 else '';cap=float(sys.argv[3]) if len(sys.argv)>3 else None
    t0=time.time();C,c,ys=build(k,drop=drop,cap=cap);print('k0',k,'drop',drop,'cap',cap,solve(C.cons,c,tl=400),'%.0fs'%(time.time()-t0),flush=True);show(ys)
