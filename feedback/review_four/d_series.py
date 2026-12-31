"""Conjecture (P): coefficients W_n of 1-e^{-K} in s^2. (i) 5 lines, order 24, arrival and all labels; (ii) targeted search min_n W_n/K1^n, n=2..8, at arrival and at interior labels."""
import sys,os;from s4 import *;from opt import cma;import b_attack as A
def W(v,vp,h,M):
    H=np.zeros((M,len(v)));H[0]=h;KK,SS,Kc,q=run(v,vp,H,True);N=len(v)
    def w(K):
        c=np.zeros_like(K);expn(K,c,0,K.shape[1],-1.);return -c
    return np.array([w(k.copy()) for k in KK]),w(Kc),KK
if __name__=='__main__' and sys.argv[1]=='lines':
    fs={'pulse':lambda x:x*np.exp(-((x-.4)/.12)**2),'pair':lambda x:np.exp(-((x-.33)/.1)**2)-.7*np.exp(-((x-.67)/.08)**2),'osc':lambda x:np.sin(18*x)*np.exp(-((x-.5)/.2)**2)}
    for q in range(3): c=np.random.default_rng(100+q).normal(size=10);fs['rand%d'%q]=lambda x,c=c:sum(a*np.cos(np.pi*(k+1)*x)/(1+k)**.5 for k,a in enumerate(c))
    for n,f in fs.items():
        for N in (121,241,361):
            v,vp=lin(1.,N);h=f(v);h*=thr(v,vp,h);w,wc,KK=W(v,vp,h,25);j=np.arange(N//12,N);j=j[wc[1,j]>1e-3*wc[1].max()];K1=wc[1,j];a=(wc[2:,j]);g=(np.arange(N)[None]>=np.arange(0,N,2)[:,None]+max(3,N//40))&(np.arange(N)[None]>=N//12)&(w[:,1]>1e-3*w[:,1].max(1,keepdims=True));r=np.where(g[:,None,:],w[:,2:]/np.maximum(w[:,1:2],1e-300)**np.arange(2,25)[None,:,None],1e9)
            print(n,N,'arrival: min W_n (n<=24) %.2e, min W_n/K1^n: %.3f at n=%d'%(a.min(),(a/K1**np.arange(2,25)[:,None]).min(),2+np.unravel_index((a/K1**np.arange(2,25)[:,None]).argmin(),a.shape)[0]),'| interior labels: negative W_n %d of %d, min ratio %.3f'%((np.where(g[:,None,:],w[:,2:],1)<0).sum(),g.sum()*23,r.min()),'sum_n<=24 W_n at s*: %.3f'%wc[1:].sum(0)[j].max(),flush=True)
def obj(c,b,m,N,full=0):
    v,vp=A.mgrid(b,N);h,_=A.fun(b,c,v);h=np.asarray(h)-h[0];h=h/abs(h).max();w,wc,KK=W(v,vp,h,9);e=np.arange(2,9)
    if m=='arr': k=wc[1];g=k>.1*k.max();g[:N//12]=False;r=np.where(g[None],wc[2:]/np.maximum(k,1e-300)[None]**e[:,None],1e9)
    else: k=w[:,1];g=(np.arange(N)[None]>=np.arange(0,N,2)[:,None]+max(3,N//40))&(k>.1*k.max())&(np.arange(N)[None]>=N//12)&(np.arange(0,N,2)[:,None]>0);r=np.where(g[:,None],w[:,2:]/np.maximum(k,1e-300)[:,None]**e[None,:,None],1e9)
    q=np.unravel_index(r.argmin(),r.shape);n=q[0 if m=='arr' else 1]+2;return (float(r[q]),int(n)) if full else float(r[q])
def job(a):
    b,m,sd=a;QC=1e9
    def F(c):
        nonlocal QC
        q=obj(c,b,m,121)
        if q<QC: q=max(q,obj(c,b,m,201));QC=min(q,QC)
        return q if np.isfinite(q) else 1e3
    g=np.random.default_rng(sd);c,y=cma(F,g.normal(size=A.dim(b)),.4,150,14,sd);return a,y,[obj(c,b,m,N,1) for N in (201,401)]
if __name__=='__main__' and sys.argv[1]=='adv':
    from multiprocessing import get_context
    F='d_adv.csv';done={l.split('|')[0] for l in open(F)} if os.path.exists(F) else set();J=[(b,m,s) for s in range(2) for m in ('arr','lab') for b in ('cos','edge','pul','log')];J=[a for a in J if '%s,%s,%d'%a not in done]
    with get_context('spawn').Pool(3) as P,open(F,'a') as fh:
        for a,y,o in P.imap_unordered(job,J): fh.write('%s,%s,%d|%.4g|'%(*a,y)+' ; '.join('%.4g (n=%d)'%q for q in o)+'\n');fh.flush()
