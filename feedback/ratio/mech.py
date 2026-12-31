"""Task 3: center law and parts. (i) near arrival: sign of d_s rate against sign of d_s (h_v)^2 at the center, and rate/(h_v^2 (v-y)/12); (ii) region of decreases: share of M by r/v, y/v; (iii) parts of the negative rate; energy part split into measure (lambda,g) and theta."""
from data import *
from multiprocessing import get_context
def job(z):
    k,eps,N=z;v=grid(k,N) if eps>.01 else (lambda c:grid(k,N,c[0],eps,c[1]))(centre(k,eps));h=L[k][1](v+1e-300);h=h*thr(v,h)*(1-eps);C,K,kap,A,S=d(v,h,h,True)
    kd,kp,X0,X1,X2,r,mu,KK,ka=S;dy=np.gradient(v)[:,None];i,j=np.indices(kd.shape);p=int(np.argmax(K));o=[]
    # near arrival: rate/(v-y) at 6 cells from the center gives h_v^2/12 at the center; its s-derivative
    n=np.arange(N//10,N-8);x=v[n+6]-v[n];c=kd[n,n+6]/x;cp=kp[n,n+6]/x;q=kp[n,n+3];big=np.abs(cp)>1e-3*np.abs(cp).max();sg=(np.sign(cp)==np.sign(q))[big].mean()
    zero=((cp[1:]<0)!=(cp[:-1]<0)).sum()
    par=[float(np.median(X[n,n+6]/kd[n,n+6]/ka[n,n])) for X in (X0,X1)]
    for nm,ok in (('v<=vK',(j<=p)&(j>i)&(j>N//12)),('v>vK',(j>p)&(j>i)&(j>N//12))):
        w=np.where(ok&(kp<0),-kp*dy,0);s=w.sum()
        if s<=0: o.append(nm+': none');continue
        rv=r/np.where(j>0,v[None,:],1);H=[w[(rv>=a)&(rv<b)].sum()/s for a,b in ((0,.05),(.05,.2),(.2,.5),(.5,1.01))];e=[(np.where(w>0,X,0)*dy).sum()/s for X in (X0,X1,X2)]
        m=w>1e-6*w.max();ce=(cp<0);col=ce[np.clip(i-n[0],0,len(n)-1)]
        o.append('%s: total M/P %.2e, share of M by r/v [0,.05,.2,.5,1]: %.2f %.2f %.2f %.2f; clock %.2f radius %.2f energy %.2f (units of M); share of M with |r|<.2 v on cones where center law gives a decrease %.2f; max |clock|*.../M-point %.2f'%(nm,s/np.where(ok&(kp>0),kp*dy,0).sum(),*H,*e,w[(rv<.2)&col].sum()/max(w[rv<.2].sum(),1e-300),(w/dy/np.maximum(np.abs(X0),1e-300))[m].max()))
    return '%-15s eps %.0e N %d center: same sign at 3 and 6 cells %.3f, share of cones with decrease %.3f, median parts/kappa_c clock %.3f radius %.3f | '%(*z,sg,(cp<0).mean(),*par)+' || '.join(o)
if __name__=='__main__':
    with get_context('fork').Pool(4) as p:
        for r in p.imap(job,[(k,e,N) for k in ('lead0','lead1','control','pair','ker_0.05_1_1.5','dbl3_-0.001','echo1') for e in (.2,.02,1e-4) for N in (401,801)]): print(r,flush=True)
