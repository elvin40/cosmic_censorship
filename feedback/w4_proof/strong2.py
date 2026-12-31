# exact certificate for the mixed (two independent fields) form: E1(f,h) >= kappa K2(f)K2(h)
from exact import *
from mixed import f,h,cr,flow,mul,add,sc,quads,D0,D1,D2,T6,q_,uu,ub,bb,one
import itertools,time
swap=lambda p:{k[8:16]+k[:8]+k[16:]:x for k,x in p.items()}
sy=lambda p:add(p,swap(p))
rh=lambda j:{(0,)*16+(j,):1.0}
def build(I0=range(36),I1=range(36),Zq=('P1','e0','e1','s00','s01','s10','s11','m0','m1'),nn=None,dropF=(),sub=None):
    p=Prob();mu=p.free('mu');p.put(D0(),None);p.put(cr(q_('e'),q_('e')),mu,0,-1);p.put(D1,None,1);p.put(D2,None,2)
    def fl(x,y,j):
        q=cr(quads[x],quads[y]);o=sc(3-j,q)
        for M,c in q.items():o=add(o,sc(c,flow(M)))
        return o
    p.put(fl('P','P',2),None,2)
    for j in (0,1):
        for x,y in itertools.combinations_with_replacement(quads,2):
            if j==0 and x=='P' and y not in('s0','s1','e'):continue
            if j==1 and x=='P' and y in('s0','m'):continue
            if (j,x,y) in dropF:continue
            c={(0,'P','s0'):1,(1,'P','s1'):2}.get((j,x,y))
            if c is not None:p.put(sc(c,fl(x,y,j)),None,j)
            else:p.put(fl(x,y,j),p.free((j,x,y)),j)
    be=add(h['g'],sc(-1,h['U']));B=[h['g'],be]
    p.gram([[sy(mul(f['P'],mul(x,y))) for y in B] for x in B],[0,1])
    Tf,Th=T6(f),T6(h);sub=sub or {}
    for z in Zq:
        q,j=z[:-1],int(z[-1]);R=sub.get(z,np.eye(6,dtype=int));n=len(R)
        ent=[[{} for _ in range(n)] for _ in range(n)]
        for a in range(n):
            for b in range(n):
                ent[a][b]=mul(rh(j),sy(mul(f[q],add(*[sc(float(R[a][i]*R[b][l]),Th[i][l]) for i in range(6) for l in range(6) if R[a][i] and R[b][l]]))))
        p.gram(ent,None)
    PB=[(i,j) for i in range(6) for j in range(6)]
    for j,I in ((0,I0),(1,I1)):
        I=[PB[i] for i in I]
        if I:p.gram([[mul(rh(j),mul(Tf[a[0]][c[0]],Th[a[1]][c[1]])) for c in I] for a in I],None)
    for x,y,j in (nn if nn is not None else [(x,y,j) for x,y in itertools.combinations_with_replacement(('P','e','m','s0','s1'),2) for j in (0,1) if (x,y)!=('P','P')]):
        p.nonneg(cr(q_(x),q_(y)),j)
    p.nnames=nn
    p.lin=[({'mu':-1},1.5),({'mu':1,(1,'e','e'):1},0) if False else ({'mu':1,(1,'e','e'):1,(1,'P','P'):-1},0),({(0,'P','s1'):-1},0)]
    return p
if __name__=='__main__':
    for nm,kw in (('full',{}),('noZm',dict(Zq=('P1','e0','e1','s00','s01','s10','s11'))),('Pe only',dict(Zq=('P1','e0','e1'))),):
        t=time.time();p=build(**kw);p.lin[-1]=({(0,'P','s1'):-1},0)
        i=p.names[(0,'P','s1')]
        K,r,c,v,b=p.matrix()
        # maximize kappa = -coef
        for k in (0,.1,.2):
            q=p.solve({(0,'P','s1'):-k});print(nm,k,None if q is None else q[:2],time.time()-t,flush=True)
