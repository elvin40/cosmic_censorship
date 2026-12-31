"""Second attack on sqrt S. Far from a strong inner region, S(y,v) -> (time integral of the mass)*int dv/v^2, so the claim contains: sqrt(int M du) is a convex function of the data.
Objective: min over labels of G/H, G=1-S1^2/(4 S0 S2), H=max_{v'<=y}K(v',v')+S0/(v-y) (strength of the causal past), so weak inner fields do not count as small G. b_far.csv
mode r: min over labels of S2/(S1^2/(4 S0)) -1 is G again; so only G is needed."""
import sys,os;import b_attack as A;from b_attack import *
def mg(b,N): return sinhgrid(1.,N,0.,2e-3,.7) if b!='cos' else lin(1.,N)
def fn(b,c,x):
    k=np.arange(1,n+1)[:,None]
    if b=='cos': B=np.cos(np.pi*k*x)
    elif b=='core': B=np.cos(np.pi*k*np.minimum(x/.12,1.))*np.exp(-(x/.12)**6)            # all structure inside r<0.12
    elif b=='core2': B=np.r_[np.cos(np.pi*k[:8]*np.minimum(x/.1,1.))*np.exp(-(x/.1)**6),[np.exp(-((x-a)/w)**2) for a,w in ((.2,.05),(.4,.08),(.65,.1),(.85,.1))]]
    elif b=='mix': B=np.array([np.exp(-((x-a)/w)**2) for a,w in ((.01,.006),(.02,.008),(.035,.012),(.06,.02),(.09,.03),(.14,.04),(.2,.06),(.3,.08),(.45,.1),(.6,.1),(.75,.1),(.9,.1))])
    return c[:n]@B,c[n:]@B
def val(c,b,f,N,full=0):
    v,vp=mg(b,N);h,d=fn(b,c,v);h=h-h[0];d=d-d[0];h=h/abs(h).max();d=d/abs(d).max();s=thr(v,vp,h,1e-3 if f<.9 else 1e-4 if f<.995 else 1e-7)*f;h=s*h
    KK,SS,Kc,c0=run(v,vp,ser(h,.3*s*d,0*h))
    if c0!=-1: return 1e3
    i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];g=max(3,N//40);S0,S1,S2=SS[:,0],SS[:,1],SS[:,2];Hm=np.maximum.accumulate(np.nan_to_num(Kc[0]))[::2][:,None]+S0/np.maximum(v[None]-v[i],1e-9)
    M=(j>=i+g)&(j>=2*g)&(i>0)&(S0>1e-3*S0.max(1,keepdims=True))&(Hm>1e-4)
    w=np.where(M,np.where(S2>0,(1-S1**2/(4*S0*np.maximum(S2,1e-300)))/np.maximum(Hm,1e-9),-1e3),1e9);k=np.unravel_index(np.argmin(np.where(np.isfinite(w),w,1e9)),w.shape)
    return (float(w[k]),float(v[2*k[0]]),float(v[k[1]]),float(Hm[k])) if full else float(w[k])
def job(a):
    b,f,sd=a;QC=1e9;g=np.random.default_rng(sd+3)
    def F(c):
        nonlocal QC
        try:
            q=val(c,b,f,121)
            if q<QC: q=max(q,val(c,b,f,201));QC=min(QC,q)
        except Exception: return 1e3
        return q if np.isfinite(q) else 1e3
    c,y=cma(F,g.normal(size=2*n),.4,260,14,sd);np.save('best/far_%s_%g_%d.npy'%a,c);o=[]
    for N in (201,401,801):
        try:o.append(val(c,b,f,N,1))
        except Exception: o.append((np.nan,)*4)
    return a,y,o
if __name__=='__main__':
    os.makedirs('best',exist_ok=True);P='b_far.csv';done={l.split('|')[0] for l in open(P)} if os.path.exists(P) else set()
    J=[(b,f,s) for s in range(3) for f in (.9,.3,.99,.9999) for b in ('core','core2','mix','cos')];J=[a for a in J if '%s,%g,%d'%a not in done]
    with get_context('spawn').Pool(6) as p,open(P,'a') as fh:
        for a,y,o in p.imap_unordered(job,J): fh.write('%s,%g,%d|%.4g|'%(*a,y)+' ; '.join('%.4g @(%.3g,%.3g) H %.3g'%q if isinstance(q,tuple) else 'collapsed' for q in o)+'\n');fh.flush()
