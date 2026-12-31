"""Is the dispersing set convex? h1,h2 critical (factor 1 = own threshold): is s*((1-t)h1+t h2) >= 1? Random pairs on [0,4]. convex.csv: seed,t,s*. Also second differences of K along the segment (at 0.97 of critical). Usage: convex.py N seeds"""
import ev_lines as EL,dn,numpy as np,sys,csv,os
from multiprocessing import get_context
R=4.
def rnd(g,r):
    t=g.integers(3)
    if t==0: return EL.multi(int(g.integers(10**6)))(r)
    if t==1: return sum(g.normal()*EL.G(r,c,w) for c,w in zip(g.uniform(.2,3,3),g.uniform(.15,.6,3)))
    return EL.G(r,g.uniform(.2,2.8),g.uniform(.1,.5))*g.choice([-1,1])
def job(a):
    sd,N=a;g=np.random.default_rng(sd);v=np.linspace(0,R,N+1);r=v+1e-300;h1,h2=[(lambda h:h*EL.thr(v,h))(rnd(g,r)) for _ in '12'];o=[]
    for t in (.1,.3,.5,.7,.9): o.append(EL.thr(v,(1-t)*h1+t*h2))
    d=.1;Km=np.inf;at=(0,0,0)
    for t in np.linspace(d,1-d,9):
        X=[dn.run(v,.97*((1-q)*h1+q*h2)) for q in (t-d,t,t+d)]
        if any(x[0] for x in X): Km=-np.inf;continue
        z=(X[0][2]-2*X[1][2]+X[2][2])[N//20:]/(X[0][2]+X[2][2]+1e-3)[N//20:];i=int(np.argmin(z))
        if z[i]<Km: Km=z[i];at=(t,v[N//20+i],X[1][2][N//20+i])
    return [sd,N]+['%.6f'%x for x in o]+['%.5g'%Km]+['%.4g'%x for x in at]
if __name__=='__main__':
    N,n=int(sys.argv[1]),int(sys.argv[2])
    with get_context('fork').Pool(4) as P,open('convex_%d.csv'%N,'w',newline='') as fh:
        w=csv.writer(fh);A=[]
        for q in P.imap(job,[(k,N) for k in range(n)]): w.writerow(q);fh.flush();A.append([float(x) for x in q])
    A=np.array(A);m=A[:,2:7].min(1);i=np.argsort(m)[:8];print('smallest s*');[print(*A[k]) for k in i];i=np.argsort(A[:,7])[:8];print('smallest second difference of K');[print(*A[k]) for k in i];print('violations s*<1-1e-5:',(m<1-1e-5).sum(),' K:',(A[:,7]<0).sum(),'of',n)
