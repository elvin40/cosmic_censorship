"""nu/mu separated waves: M minus the boundary functional evaluated on the ACTUAL high wave and ACTUAL ray at time t.
B[h_nu]= -(1/2) q_0 a(xdot,xdot)/(q.xdot)/omega * e^{i phase}; its first variation under the low wave is subtracted."""
import numpy as np,sys
from kernel import *
from boxes import M,f1,temporal
def res(p,A,q,B):      # p low, q high
    pq=p@eta@q; qu=eta@q; psi=(qu@A@qu)/(2j*pq); x1,v1=dx(p,A); F=f1(q,B)
    H=temporal(h2(p,A,q,B),p+q)-1j*psi*B; qL=q@L
    phase=1j*(q@x1+psi)*F
    var=F*(1j*psi*p[0]/q[0]-(1j*psi*(p@L)+q@v1)/qL-f1(p,A))-0.5*q[0]*(L@H@L)/qL-q[0]*(L@B@v1)/qL
    return M(p,A,q,B)-phase-var
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); rows=[]
for e in np.arange(0,9):
    for _ in range(n):
        r=10.**e; a1=rng.uniform(-min(e,4)-.5,.5) ; 
        # angles sampled logarithmically down to theta^2~1/r^1.5, also backward
        P=1.; D=10**rng.uniform(-3,3); P1,D1=P/(P+D)*2,D/(P+D)*2
        t=10**rng.uniform(-1.5*e-1,1); P2,D2=2*r/(1+t),2*r*t/(1+t)
        p,A=wave(P1,D1,0,1,rng.uniform(0,np.pi)); q,B=wave(P2,D2,rng.uniform(0,2*np.pi),rng.choice([1,-1]),rng.uniform(0,np.pi))
        w=np.sqrt(P1*D1)*np.sqrt(P2*D2)/r; k=p+q
        rows.append([e,D2,abs(res(p,A,q,B))*w*min(1,abs(k@L)/(D1+D2))])
o=np.array(rows)
for e in np.arange(0,9):
    v=o[o[:,0]==e][:,2]; print("nu/mu=1e%d  max %.3e  99%% %.3e  max*(nu/mu)^(1/2) %.3f"%(e,v.max(),np.quantile(v,.99),v.max()*10**(e/2)))
