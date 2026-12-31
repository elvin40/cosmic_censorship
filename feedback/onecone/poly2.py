"""poly.py plus future generators coupled in r:
 h = al*n + r(a e + x w + V1) + r^2(rho R + V2) + V0 >= 0 where
 al g^2 + r(a g^2 + x b^2) + r^2 rho (g-J)^2 - [V0dot + r(V1dot-V1) + r^2(V2dot-2V2)] is PSD in (g,J,b) for all r>=0 and V0(J,J)>=0."""
from poly import *
VQ=[P(JJ=1),P(Jb=1),P(bb=1)]
def sym(L,l,X,off=0,k=-1.):
    "L += k * z^T X z at level l"
    for i in range(3):
        for j in range(3): L.v(mul(Z[i],Z[j]),l,X,i+3*j,k)
def future(C):
    """returns list of (poly, level, var, idx) for a generic coupled element h"""
    v=cp.Variable((4,1));W=cp.Variable((9,1));C.cons+=[v[0,0]>=0,v[3,0]>=0,v[1,0]>=0,W[0,0]+W[1,0]+W[2,0]>=0]
    F=Lin();gg=P(gg=1)
    F.v(gg,0,v,0);F.v(gg,1,v,1);F.v(P(bb=1),1,v,2);F.v(be2,2,v,3)
    for l in range(3):
        for i,m_ in enumerate(VQ): F.v(add(flow(m_),sc(-float(l),m_)),l,W,3*l+i,-1.)
    # PSD for all r>=0: X0 + r X1 + r^2 X2 with coupling, plus r*Y
    B=cp.Variable((6,6),PSD=True);Y=cp.Variable((3,3),PSD=True)
    for i in range(3):
        for j in range(3):
            p=mul(Z[i],Z[j]);F.v(p,0,B,i+6*j,-1.);F.v(p,1,B,(i+3)+6*j,-1.);F.v(p,1,B,i+6*(j+3),-1.);F.v(p,2,B,(i+3)+6*(j+3),-1.);F.v(p,1,Y,i+3*j,-1.)
    C.cons.append(F.close());C.log.append(('future',None,(v,W)))
    return [(n,0,v,0),(e,1,v,1),(w,1,v,2),(R,2,v,3)]+[(m_,l,W,3*l+i) for l in range(3) for i,m_ in enumerate(VQ)]
def build2(k0=None,taus=(0,1),levels=3,cap=None,c1=0.,gensA=(1.8,3.)):
    C=Cert(gens(gensA));L=Lin();c=cp.Variable((1,1))
    for l in range(3): L.c(mul(be2,KK[l]),l)
    L.v(mul(be2,kap),0,c,0,-1.)
    for M2 in (be2,P(gg=1),P(JJ=1),P(bb=1)):       # multipliers
        for p,l,v,i in future(C): L.v(mul(M2,p),l,v,i,-1.)
    ys=[]
    for l in range(levels):
        M=[a for a in quart if order(a)>=l+1];y=cp.Variable((len(M),1));ys.append((M,y))
        for i,a in enumerate(M): L.v(add(flow({a:1.}),{a:-(l+1.)}),l,y,i)
        C.cons+=limcons(M,y,l)
        if cap: C.cons.append(cp.abs(y)<=cap)
    if k0 is not None:
        for l in range(levels+1):
            LL=Lin()
            for j in (l,l-1):
                if 0<=j<levels:
                    M,y=ys[j]
                    for i,a in enumerate(M): LL.v({a:1.},0,y,i)
            if l in taus:
                for p,v,i in C.S2('tau%d '%l): LL.v(mul(kap,p),0,v,i);L.v(mul(be2,p),l+1,v,i,-k0)
            C.S4(LL,0,0);C.cons.append(LL.close())
    C.S4(L,0,2);C.cons.append(L.close());return C,c,ys
if __name__=='__main__':
    k=None if sys.argv[1]=='q' else float(sys.argv[1]);cap=float(sys.argv[2]) if len(sys.argv)>2 else None
    t0=time.time();C,c,ys=build2(k,cap=cap);print('k0',k,'cap',cap,solve(C.cons,c,tl=450),'%.0fs'%(time.time()-t0),flush=True);show(ys)
