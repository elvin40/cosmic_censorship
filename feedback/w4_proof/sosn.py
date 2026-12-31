# full SOS test on n cells: largest c with W4 - c K2^2 a sum of squares, against the minimum of the ratio
import itertools,numpy as np,cvxpy as cp
from gform import tensor
from parts import minim
for lab,mk in (('limit',lambda n:np.concatenate([[0],2.0**np.arange(n)])/2.0**(n-2)),('V=1',lambda n:np.geomspace(1,200,n+1))):
    for n in (3,4,5,6,8):
        e=mk(n);I,k=tensor(e);sk=1/np.sqrt(k);s2=np.outer(sk,sk).ravel();I=I*np.outer(s2,s2)
        pr=list(itertools.combinations_with_replacement(range(n),2));N=len(pr);G=cp.Variable((N,N),PSD=True);c=cp.Variable();p={}
        for a,b,x,y in itertools.product(range(n),repeat=4):
            q=tuple(sorted((a,b,x,y)));p.setdefault(q,[0,0]);p[q][0]+=I[a*n+b,x*n+y];p[q][1]+=(a==b)*(x==y)
        t={}
        for i,u in enumerate(pr):
            for j,v in enumerate(pr):t.setdefault(tuple(sorted(u+v)),[]).append(G[i,j])
        P=cp.Problem(cp.Maximize(c),[sum(t[q])==p[q][0]-(.5+c)*p[q][1] for q in t]);P.solve(solver=cp.CLARABEL)
        w=np.linalg.eigvalsh(G.value);m,_=minim(I,np.ones(n),12);print(lab,n,'SOS c %.5f'%c.value,'min ratio %.5f'%(m-.5),'Gram size',N,'rank(>1e-5 rel)',int((w>1e-5*w[-1]).sum()),flush=True)
