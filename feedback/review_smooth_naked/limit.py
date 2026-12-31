"""(1) zero-mean critical <zeta^2> with the full Taylor start, one harmonic; (2) short-period limit: averaged ODE in s, exterior decided by (mean m, <zeta^2>) only."""
import os; os.environ['OMP_NUM_THREADS']='1'
from core import *; from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
def zero(q):
    f,n=q; P=f*P0;t=np.arange(n)*P/n;a,b=.3,.985; g=lambda A:series(A*2**.5*np.cos(2*np.pi*t/P),P)
    def nk(A):
        try: return rays(g(A))[0]=='naked'
        except Bad: return False
    for _ in range(12):
        A=(a+b)/2; a,b=(A,b) if nk(A) else (a,A)
    c=g(a); return f,n,a*a,march(c)[0],rays(c,dt=.005,gap=.015)[0],abs(c['th']).max(),c['a'].max()
def avg(m,a0,full=False):       # zeta-bar=-m; a0=<zeta^2>; oscillating part drops from theta; smooth start q from series with constant a0
    n=1; s0=1e-3; M=7; K=[1+a0];A=[a0];Z=[-m];W=[1.];T=[m/a0]; c=lambda X,Y,j:sum(X[i]*Y[j-i] for i in range(j+1))
    for j in range(1,M+1):
        f=[c(T,T,i)-A[i] for i in range(j)];K.append(c(K,f,j-1)/j);A.append(K[-1]);Z.append(-(c(A,Z,j-1)+T[j-1])/j);W.append(c([A[i]-(i==0) for i in range(j)],W,j-1)/j)
        Y=[c(A,T,i)+Z[i] for i in range(j)]+[sum(A[i]*T[j-i] for i in range(1,j+1))+Z[j]]
        S=sum(W[i]*Y[j-i] for i in range(j+1))+sum(W[i]*(j-i+1)*T[j-i+1] for i in range(2,j+1)); T.append(S/(j*(1-a0)-a0))
    p=s0**np.arange(M+1)
    def g(l,y):
        s=np.exp(l);lk,z,lw,t=y;a=np.expm1(lk);w=np.exp(lw); return s*np.array([t*t-a,-a*z-t,a-1,w*(a*t+z)/(-np.expm1(lw))])
    e1=lambda l,y:y[0]-np.log(1e4);e2=lambda l,y:y[2]+1e-9;e1.terminal=e2.terminal=True
    r=solve_ivp(g,[np.log(s0),np.log(60)],[np.log(p@K),p@Z,np.log(p@W),p@T],method='LSODA',rtol=1e-10,atol=1e-13,events=[e1,e2])
    return 'trapped' if len(r.t_events[0]) else 'w1' if len(r.t_events[1]) else 'naked' if r.status==0 else 'fail'
if __name__=='__main__':
    print('zero mean, one harmonic: P/P0, n, critical <zeta^2>, march, finer rays, max|theta0|, max a')
    with Pool(12) as p:
        for r in p.imap(zero,[(f,n) for f in (1/16,1/8,1/4,1/2,1,2,4) for n in (48,96)]): print(*r,flush=True)
    print('short-period limit: a0, outcome over m=0.01..: critical m, ratio m/a0, next outcome')
    for a0 in (.02,.05,.1,.15,.2,.25,.3,.35,.4,.42,.44,.46,.48,.49,.51,.52,.54,.56,.6,.65,.7,.72,.74,.77,.85,.9,.95):
        ms=np.linspace(.002,a0**.5,400); o=[avg(m,a0) for m in ms]; i=next((i for i,x in enumerate(o) if x!='naked'),None)
        print(a0, 'none' if i==0 else 'all' if i is None else '%.4f %.4f'%(ms[i-1],ms[i-1]/a0),o[i] if i is not None else '','later naked:',sum(x=='naked' for x in o[i:]) if i is not None else 0,'sqrt(a0) %.3f'%a0**.5,flush=True)
