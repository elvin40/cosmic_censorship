import sys;import labels as L
from multiprocessing import get_context
if __name__=='__main__':
    J=[(k,x,N,dr) for k in (0,1,2,4,6,7,15,18,22,30) for x in (1e-4,1e-2,.1,.5) for dr in (0,1) for N in (300,600,1200)]
    with get_context('fork').Pool(5) as P:
        for q in P.imap(L.job2,J): print(q[0],'dir',q[1],'x',q[2],'N',q[3],'max Fss/|Fs|',q[17],'at K',q[18],q[19],'| min kap/(e^K-1)',q[20],'maxK',q[21],flush=True)
