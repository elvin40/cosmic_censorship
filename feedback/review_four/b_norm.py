"""Scale-free form of the test: G/(S/(v-y)), G=1-S1^2/(4 S0 S2). For weak fields G=3*F4/Q along d=h, so this ratio stays finite there. b_norm.csv. Bases of b_far (core2, mix, cos) and b_far2 (deep, logp, log, ramp)."""
import sys,os;import b_far as BF;f1,m1=BF.fn,BF.mg
import b_far2 as B2;from b_far2 import *
f2,m2=BF.fn,BF.mg;old=('core2','mix','cos')
def val(c,b,f,N,full=0):
    v,vp=(m1 if b in old else m2)(b,N);h,d=(f1 if b in old else f2)(b,c,v);h=np.asarray(h);d=np.asarray(d);h=h-h[0];d=d-d[0];h=h/abs(h).max();d=d/abs(d).max();s=thr(v,vp,h,1e-3 if f<.9 else 1e-4 if f<.995 else 1e-7)*f;h=s*h
    KK,SS,Kc,c0=run(v,vp,ser(h,.3*s*d,0*h))
    if c0!=-1: return 1e3
    i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];g=max(3,N//40);S0,S1,S2=SS[:,0],SS[:,1],SS[:,2];x=S0/np.maximum(v[None]-v[i],1e-300)
    M=(j>=i+g)&(j>=2*g)&(i>0)&(S0>1e-3*S0.max(1,keepdims=True))&(x>1e-6);w=np.where(M,np.where(S2>0,(1-S1**2/(4*S0*np.maximum(S2,1e-300)))/np.maximum(x,1e-300),-1e6),1e9);k=np.unravel_index(np.argmin(np.where(np.isfinite(w),w,1e9)),w.shape)
    return (float(w[k]),float(v[2*k[0]]),float(v[k[1]]),float(x[k]),float(np.nanmax(Kc[0]))) if full else float(w[k])
def job(a):
    b,f,sd=a;QC=1e9;n0={'deep':241,'ramp':241,'logp':161,'log':161}.get(b,121);g=np.random.default_rng(sd+11);w={'deep':'far2_deep_0.999_0','logp':'far2_logp_0.95_0'}.get(b)
    def F(c):
        nonlocal QC
        try:
            q=val(c,b,f,n0)
            if q<QC: q=max(q,val(c,b,f,n0*3//2//2*2+1));QC=min(QC,q)
        except Exception: return 1e3
        return q if np.isfinite(q) else 1e3
    c0=np.load('best/%s.npy'%w) if w and sd==0 else g.normal(size={'deep':24,'ramp':11,'logp':9,'log':24}.get(b,24));c,y=cma(F,c0,.3,260,14,sd);np.save('best/norm_%s_%g_%d.npy'%a,c);o=[]
    for N in (241,481,961):
        try:o.append(val(c,b,f,N,1))
        except Exception:o.append(1e3)
    return a,y,o
if __name__=='__main__':
    P='b_norm.csv';done={l.split('|')[0] for l in open(P)} if os.path.exists(P) else set();J=[(b,f,s) for s in (0,1) for f in (.9,.3,.999) for b in ('deep','logp','core2','mix','cos','log','ramp')];J=[a for a in J if '%s,%g,%d'%a not in done]
    with get_context('spawn').Pool(10) as p,open(P,'a') as fh:
        for a,y,o in p.imap_unordered(job,J): fh.write('%s,%g,%d|%.4g|'%(*a,y)+' ; '.join('%.4g @(%.3g,%.3g) S/(v-y) %.2e Kmax %.3g'%q if isinstance(q,tuple) else 'collapsed' for q in o)+'\n');fh.flush()
