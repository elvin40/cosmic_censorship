"""Taylor kernel of K_4 on increasing steps: P4(a,b,c,d)=polarized K_4 on Heaviside steps H_a,H_b,H_c,H_d (steps with ramp of one tent cell). Sign of all entries. Also K_2: P2(a,b)."""
import sys;sys.path[:0]=['../convex_proof','../pairing','../review_scan','../scan']
from quartic import *
from itertools import combinations_with_replacement as cwr,combinations
from collections import Counter
def P(v,S,ix,c):
    # polarization: 1/(n!) sum over subsets (-1)^(n-|s|) F(sum s)
    n=len(ix);o=0.
    for m in range(1,n+1):
        for s in combinations(range(n),m): o+=(-1)**(n-m)*c(tuple(sorted(ix[i] for i in s)))
    return o/(2 if n==2 else 24)
for M,q in ((8,10),(8,20),(8,40)):
    N=M*q+1;v=np.linspace(0,1,N);x=v*M;S=np.array([np.clip(x-i,0,1) for i in range(M)]);C={}
    def ev(t):
        if t not in C: a,b=terms(v,sum(S[i] for i in t));C[t]=(a.sum(),b)
        return C[t]
    o=sorted((P(v,S,ix,lambda t:ev(t)[0]),ix) for ix in cwr(range(M),4));o2=sorted((P(v,S,ix,lambda t:ev(t)[1]),ix) for ix in cwr(range(M),2))
    print(N,'P2 min %.3e max %.3e'%(o2[0][0],o2[-1][0]),'| P4: negative %d of %d; lowest'%(sum(a<0 for a,_ in o),len(o)),['%.2e %s'%a for a in o[:6]],'highest','%.2e %s'%o[-1],flush=True)
