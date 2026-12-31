# exact certificate W4 >= (kappa/2) K2^2 (one field)
from exact import *
from sdp1 import mono,mul,add,sc,U,b,g,P,e,m,s0,s1,be,g2,flow,Fmons,name,V
import itertools
def build(quart=('e','m','s0','s1','UU','Ub','bb','gU','gb'),Zs=('e','m','s0','s1')):
    p=Prob();UU=mul(U,U);Ub=mul(U,b);bb=mul(b,b);Q={'P':P,'e':e,'m':m,'s0':s0,'s1':s1,'UU':UU,'Ub':Ub,'bb':bb,'gU':mul(g,U),'gb':mul(g,b)}
    D0=add(mul(e,e),sc(-1,mul(e,UU)),mul(e,m),mul(m,UU),sc(-.5,mul(UU,UU)),mul(P,s0));D1=add(sc(2,mul(P,s1)),sc(-2,mul(P,Ub)))
    p.put(D0,None);p.free('mu');p.put(mul(e,e),p.names['mu'],0,-1);p.put(D1,None,1);p.put(mul(P,P),None,2)
    # F2=P^2 fixed; F1 has 2 P s1 ; F0 has P s0
    fl=lambda M,j:add(sc(3-j,{M:1.0}),flow(M));p.put(fl(mono('P','P'),2),None,2)
    for M in Fmons(('U','b','P','e','m','s0','s1')):
        for j in (0,1):
            if j==0 and M[3] and M not in(mono('P','s0'),mono('P','s1'),mono('P','e')):continue
            if j==1 and M[3] and M in(mono('P','s0'),mono('P','m')) :continue
            c={mono('P','s0'):1}.get(M) if j==0 else {mono('P','s1'):2}.get(M)
            if c is not None:p.put(sc(c,fl(M,j)),None,j)
            else:p.put(fl(M,j),p.free((j,M)),j)
    L=[g,U,b];LL=lambda B:[[mul(x,y) for y in B] for x in B]
    p.gram([[mul(P,q) for q in r] for r in LL([g,be])],[0,1]);p.gram([[mul({mono('r'):1.0},mul(P,q)) for q in r] for r in LL(L)],None)
    for z in Zs:
        if z=='s0' or z=='s1' or z=='m':continue
        for j in (0,1):p.gram([[mul({(0,)*8+(j,):1.0},mul(Q[z],q)) for q in r] for r in LL(L)],None)
    for j in (0,1):
        qu=[x for x in quart if j==0 or x!='e'];p.gram([[mul({(0,)*8+(j,):1.0},mul(Q[x],Q[y])) for y in qu] for x in qu],None)
    for x,y,j in (('e','P',0),('m','e',0),('m','e',1),('s0','e',0),('s0','e',1),('s1','e',0),('s1','e',1)):p.nonneg(mul(Q[x],Q[y]),j)
    p.lin=[({'mu':-1},1.5),({'mu':1,(1,mono('e','e')):1,(1,mono('P','P')):-1},0),({(0,mono('P','s1')):-1},0)]
    return p
if __name__=='__main__':
    p=build()
    for k in (Fr(1,5),Fr(3,10),Fr(2,5),Fr(9,20)):
        fix={(0,mono('P','s1')):-k};r=p.solve(fix,margin=True,bound=100);print(k,None if r is None else r[:2],flush=True)
        if r and r[2] is not None and r[1]>1e-7:
            for den in (10**3,10**4,10**5,10**6,10**8):
                zz=p.exact(r[2],fix,den);v=p.verify(zz) if zz else 'no';print('  den',den,v,flush=True)
                if v=='OK':
                    pickle.dump((k,zz,{q:zz[i] for q,i in p.names.items() if q[0] not in('g','nn')}),open('strong1_%d.pkl'%(100*k),'wb'));break
