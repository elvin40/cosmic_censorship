"""Same ratio with K compared at fixed radius r on the ray (instead of fixed cone label y). kappa_r=kappa+(mu/((1-mu)r)) r1. radius.log"""
from data import *
from multiprocessing import get_context
def job(z):
    k,eps,N=z
    if eps>.01: v=grid(k,N);c=0
    else: c,ex=centre(k,eps);v=grid(k,N,c,eps,ex)
    h=L[k][1](v+1e-300);h=h*thr(v,h)*(1-eps);C,K,kap,A,S=d(v,h,h,True)
    if C: return z,C
    p=int(np.argmax(K));o=[]
    for nm,J in (('v<=vK',range(N//12,p+1)),('v>vK',range(p+1,N))):
        b=(0,);mn=(9e9,)
        for j in J:
            q=slice(0,j-1);kd,r,mu,ka=S[0,q,j],S[5,q,j],S[6,q,j],S[8,q,j];r1=-S[3,q,j]*r/2/np.where(kd>0,kd,1);kr=np.r_[ka+mu/(1-mu)/r*r1]
            x=np.diff(np.r_[0,kr]);P=np.cumsum(np.maximum(x,0));M=np.cumsum(np.maximum(-x,0));w=np.where(P>1e-9*P.max(),M/np.maximum(P,1e-300),0);i=int(np.argmax(w))
            if w[i]>b[0]: b=(w[i],v[j],r[i]/v[j],mu[i],kr[i],ka[i])
            m=(kr/kr.max()).min() if len(kr) else 0
            if m<mn[0]: mn=(m,v[j])
        o.append('%s: max M/P %.4f'%(nm,b[0])+(' (v %.3f r/v %.3f mu %.2g kappa_r %.3g kappa_y %.3g)'%b[1:] if len(b)>1 else '')+' lowest kappa_r/max %.3g;'%mn[0])
    return '%-16s eps %.0e N %d '%z+' '.join(o)
if __name__=='__main__':
    with get_context('fork').Pool(3) as p:
        for r in p.imap(job,[(k,e,N) for k in ('control','pair','lead2','ker_0.05_1_1.5','dbl3_-0.001','echo1','rand0') for e in (.5,.05,1e-2,1e-4,1e-6) for N in (301,601)]): print(r,flush=True)
