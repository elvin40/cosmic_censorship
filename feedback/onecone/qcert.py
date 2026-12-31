"""Exact rational certificate Phi >= c1*kappa*E + c2*E^2 on one cone (a=1), mu fixed (mu=1: S has coefficient 1). Uses the builder of w4_proof/strong1.py (read only)."""
import sys,json,pickle;sys.path.insert(0,'../w4_proof')
from fractions import Fraction as Fr
from strong1 import build,mono,name
def prob(c2):
    p=build();p.lin=[({'mu':-1},1.5),({'mu':1,(1,mono('e','e')):1,(1,mono('P','P')):-1},-c2),({(0,mono('P','s1')):-1},0)];return p
if __name__=='__main__':
    mu=Fr(sys.argv[1]);best=[]
    for a in sys.argv[2:]:
        c1,c2=map(Fr,a.split(','));p=prob(c2);fix={(0,mono('P','s1')):-c1,'mu':mu};r=p.solve(fix,margin=True,bound=100)
        ok=None
        if r and r[2] is not None and r[1]>1e-6:
            for den in (10**3,10**4,10**5,10**6,10**8):
                zz=p.exact(r[2],fix,den);v=p.verify(zz) if zz else 'no'
                if v=='OK':
                    ok=den;json.dump(dict(c1=str(c1),c2=str(c2),mu=str(mu),F={'%d|%s'%(q[0],name(q[1])):str(zz[i]) for q,i in p.names.items() if q[0] in(0,1)},blocks=[[[str(zz[i]) for i in row] for row in B] for B in p.blocks],
                        nonneg=[[*q,str(zz[i])] for q,i in zip([('e','P',0),('m','e',0),('m','e',1),('s0','e',0),('s0','e',1),('s1','e',0),('s1','e',1)],p.nn)]),open('qcert_%s_%s_%s.json'%(str(mu).replace('/','o'),str(c1).replace('/','o'),str(c2).replace('/','o')),'w'),indent=0);break
        print('mu',mu,'c1',c1,'c2',c2,'margin',None if r is None or r[1] is None else '%.2e'%r[1],'exact den',ok,flush=True)
