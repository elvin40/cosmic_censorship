"""3(a),(b): on lines s h0, exact third-order series in s. One row per (line, eps, N). ab.jsonl, skip-if-done.
r_*: min of kappa/(2(e^K-1)) over all labels v-y>=3 rays with K>=floor (floors 1e-6, .02, .3), ra_*: at arrival. co: min of 1-K_s^2/K_ss over labels, coa: at arrival. br: abs(K_sss)/K_ss^1.5 on the ray with the largest K at arrival."""
from lines import *;import json
from multiprocessing import get_context
C0={}
def job(z):
    n,e,N=z;l=ALL[n];R,f=l[:2];ex=l[2] if len(l)>2 else .23
    try:
        if e>.05: g=(lambda m:base(n,l,m));c=None
        elif n[:8]=='ref_log1': c=1.;g=lambda m:clus(1.,m,1.,min(1e-4,.1*e),.75)
        else: c,q=cray(R,f,601,ex,max(e,1e-8));g=q(e)
        v,vp=g(N);h=f(v);t=thr(v,vp,h,1e-15);h=t*(1-e)*h;A,E,C,T,last,m=go(v,vp,[h,h,0*h,0*h],store=1,jump=1e9)
        res=float(np.nanmax(C[:,8]));ok=last==N-1 and res<TOL
        if not ok: return dict(z=list(z),fail=[last,m],res=res)
        K=Klog(np.moveaxis(A[:,0],1,0),vp);Ka=Klog(E,vp[::2]);j0=max(4,N//50);i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];g1=(j>=i+3)&(j>=j0);o=dict(z=list(z),res=res,c=c,thr=t)
        with np.errstate(all='ignore'):
            r=K[1]/(2*np.expm1(K[0]));ra=Ka[1]/(2*np.expm1(Ka[0]));ja=np.arange(0,N,2)>=j0
            for fl in (1e-6,.02,.3):
                w=np.where(g1&(K[0]>=fl),r,np.inf);k=np.unravel_index(w.argmin(),w.shape);o['r_%g'%fl]=[float(w[k]),float(v[2*k[0]]),float(v[k[1]]),float(K[0][k])]
                w=np.where(ja&(Ka[0]>=fl),ra,np.inf);k=int(w.argmin());o['ra_%g'%fl]=[float(w[k]),float(v[2*k]),float(Ka[0,k])]
            s2=2*K[2];w=np.where(g1&(K[0]>1e-9)&(s2>1e-8*np.where(g1,s2,0).max(1,keepdims=True)),1-K[1]**2/s2,np.inf);k=np.unravel_index(w.argmin(),w.shape);o['co']=[float(w[k]),float(v[2*k[0]]),float(v[k[1]])];o['neg']=int((np.where(g1&(K[0]>1e-9),s2,1)<=0).sum())
            w=np.where(ja&(Ka[0]>1e-9),1-Ka[1]**2/(2*Ka[2]),np.inf);k=int(w.argmin());o['coa']=[float(w[k]),float(v[2*k])]
            p=int(np.argmax(np.where(ja,Ka[0],0)));o['br']=[float(abs(6*Ka[3,p])/(2*Ka[2,p])**1.5),float(v[2*p]),float(Ka[0,p])]
        return o
    except Exception as x: return dict(z=list(z),error=repr(x)[:200])
ALL={**B,**lab(),**refs(),**chains()}
if __name__=='__main__':
    P=H+'/ab.jsonl';done={tuple(json.loads(l)['z']) for l in open(P)} if os.path.exists(P) else set()
    J=[(n,e,N) for N in (401,801,1601) for e in (.5,.1,1e-2,1e-3,1e-4,1e-6,1e-8) for n in ALL if (e>=1e-4 or n in B) and (N<1601 or n in B or n[:5]=="chain")]
    if len(sys.argv)>2: J=[j for j in J if j[0].startswith(sys.argv[2])]
    J=[j for j in J if j not in done]
    with get_context('fork').Pool(int(sys.argv[1])) as p,open(P,'a') as fh:
        for r in p.imap_unordered(job,J): fh.write(json.dumps(r)+'\n');fh.flush()
