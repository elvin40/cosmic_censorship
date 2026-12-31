"""Continue the lowest datum of b_far2 (deep, 0.999): objective G itself at any label in the outer zone, several step sizes and fractions; plus direct data on the lowest point (S0,S1,S2, K, L0). b_push.csv"""
import sys,os;import b_far2 as B2
from b_far2 import *
def info(c,b,f,N):
    r=BF.val(c,b,f,N,1)
    if not isinstance(r,tuple): return 'collapsed'
    v,vp=BF.mg(b,N);h,d=BF.fn(b,c,v);h=h-h[0];d=d-d[0];h=h/abs(h).max();d=d/abs(d).max();s=thr(v,vp,h,1e-3 if f<.9 else 1e-4 if f<.995 else 1e-7)*f;KK,SS,Kc,_=run(v,vp,ser(s*h,.3*s*d,0*h));i=int(np.searchsorted(v[::2],r[1]-1e-15));j=int(np.searchsorted(v,r[2]-1e-15));q=SS[i,:,j];w=np.nanargmax(Kc[0]);ov=np.corrcoef(h,d)[0,1]
    return 'G/H %.4e @(%.3g,%.3g) H %.3g G %.3e S/(v-y) %.2e S1/S %.3g S2/S %.3g Kmax %.3g at v=%.2e corr(h,d) %.3f'%(*r,1-q[1]**2/4/q[0]/q[2],q[0]/(v[j]-v[2*i]),q[1]/q[0],q[2]/q[0],Kc[0,w],v[w],ov)
def job(a):
    src,b,f,sg,sd=a;QC=1e9;n0=241
    def F(c):
        nonlocal QC
        try:
            q=BF.val(c,b,f,n0)
            if q<QC: q=max(q,BF.val(c,b,f,361));QC=min(QC,q)
        except Exception: return 1e3
        return q if np.isfinite(q) else 1e3
    c,y=cma(F,np.load('best/%s.npy'%src),sg,320,16,sd);np.save('best/push_%s_%g_%g_%d.npy'%(b,f,sg,sd),c);return a,y,[info(c,b,f,N) for N in (361,721,1441)]
if __name__=='__main__':
    if sys.argv[1]=='look':
        for f in (.95,.99,.999,.9999,.99999): print('same data, f',f,[info(np.load('best/far2_deep_0.999_0.npy'),'deep',f,N) for N in (481,961)],flush=True)
        for N in (481,961): print('deep .7 data',info(np.load('best/far2_deep_0.7_0.npy'),'deep',.7,N),flush=True)
    else:
        P='b_push.csv';done={l.split('|')[0] for l in open(P)} if os.path.exists(P) else set();J=[('far2_deep_0.999_0','deep',f,sg,sd) for sd in (0,1) for f in (.999,.9,.99999) for sg in (.05,.3)]+[('far2_logp_0.95_0','logp',f,.1,0) for f in (.95,.999)];J=[a for a in J if '%s,%s,%g,%g,%d'%a not in done]
        with get_context('spawn').Pool(9) as p,open(P,'a') as fh:
            for a,y,o in p.imap_unordered(job,J): fh.write('%s,%s,%g,%g,%d|%.4g|'%(*a,y)+' ; '.join(o)+'\n');fh.flush()
