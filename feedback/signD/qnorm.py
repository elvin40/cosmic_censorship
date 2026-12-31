"""lam_Q = mean <w,S_xi>_Q / <w,w>_Q in the norm Q of ECHOING.md (1.1) (no projection), V h=S/c. Also trial D: V F_D = M D, quotient <F_D... not used. Ratio at each time averaged (log-derivative form) and ratio of means."""
from core import *
def lamQ(nm,d,X=12.,nt=24):
    b=make(nm,X,d); xi=b.G.xi; q=np.abs(b.C[-1]); mn=np.minimum.outer(xi,xi); K=.5*np.exp(-abs(np.subtract.outer(xi,xi)))*(1-np.exp(-mn))**2*np.outer(q,q); n=[];m=[]
    for k in range(nt):
        t=b.t0+(k+.5)*b.H/nt; w=b.wt(t); S=b.L(t,parts=True)[2]@w; n.append(w@K@S); m.append(w@K@w)
    n,m=np.array(n),np.array(m); return dict(name=nm,d=d,lamQ=n.sum()/m.sum(),lamQt=(n/m).mean(),mn=(n/m).min())
if __name__=='__main__':
    N=['path %g'%s for s in (.3,.4,.5,.6,.7,.8,.9,.95,1.)]+ROUGH+CSS+['css %.10f'%K for K in (.8093510178,.8395110413)]
    for d in (.05,.025):
        for nm in N: r=lamQ(nm,d); open(HERE+'/qnorm.jsonl','a').write(json.dumps({k:(float(v) if k!='name' else v) for k,v in r.items()})+'\n')
