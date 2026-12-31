"""Refine the best seeds of each batch: fixed rates at n=10,12,14, then (if small) released. Reads runs/*.npy or reruns from the seed."""
from pinsearch import *
from ident import defect
def defect_in(S,c,cw,rmax=.75):
    w=S.w; S.w=np.where(np.hypot(S.x,S.z)<rmax,w,0); d=float(defect(S,c,cw,8)[-1]); S.w=w; return d
def ref(batch,sd,tw,k,So):
    f=OUT+f'{batch}_{sd}.npy'; out=dict(batch=batch,seed=sd,k0=k,tw=tw,m=[],f=[],psi=[],k=[],D=[])
    rng=np.random.default_rng(sd); c=seedC(So[6,tw],rng,tw); A0=float(np.exp(rng.uniform(np.log(.05),np.log(.6)))) if batch in 'WG' else 0; pin=(lambda S:Both(S,k,A0)) if A0 else (lambda S:KPin(S,k))
    c,h=So[6,tw].newton(c,it=60,stall=12,extra=pin(So[6,tw])); prev=6
    for n in (8,10,12):
        S=So[n,tw]; c=lift(So[prev,tw],S,c); prev=n; c,h=S.newton(c,it=120,stall=30,extra=pin(S)); s=summary(S,c); q=axis_kappa(S,c); out['m'].append(float('%.3g'%h[-1])); out['f'].append(float('%.3g'%S.fine(c))); out['psi'].append(round(s['psi'],4)); out['D'].append(float('%.2g'%s['D'])); out['k'].append([round(float(v[0]),4) for v in q] if q else None)
        U=S.Jf@c; R=np.sqrt((ricci_all(U)**2).sum(1)); I=np.sqrt(np.abs(IJ(U)[0])/6); rr=np.hypot(S.xf,S.zf); i=int(np.argmax(I)); inn=rr<.75
        out.setdefault('ring',[]).append(dict(curvmax=float('%.3g'%I[i]),at=[round(float(rr[i]),3),round(float(S.zf[i]/rr[i]),3)],curv_in=float('%.3g'%I[inn].max()),ric_in=float('%.2g'%R[inn].max()),ric_max=float('%.2g'%R.max())))
        df=min(defect_in(S,c,cw)for cw in np.arange(.1,1.95,.1)); out.setdefault('kd',[]).append(float('%.2g'%df))
        if h[-1]>.1: break
    np.save(OUT+f'ref_{batch}_{sd}.npy',c); return out
if __name__=='__main__':
    So={(n,t):Solver(n,t) for n in (6,8,10,12) for t in (False,True)}; o='runs/refine.jsonl'; done={(d['batch'],d['seed']) for d in map(json.loads,open(o))} if os.path.exists(o) else set()
    for a in sys.argv[1:]:
        b,N=a.split(':'); D=[json.loads(l) for l in open(OUT+b+'.jsonl')]; D=[d for d in D if 'm8' in d]
        if b=='C': D=[d for d in D if d['k0'][0]<.65 and d['k0'][1]<.65]
        D=sorted(D,key=lambda d:min(d.get('m10',9),d['m8']))[:int(N)]
        for d in D:
            if (b,d['seed']) in done: continue
            r=ref(b,d['seed'],d['tw'],d['k0'],So); print(json.dumps(r),flush=True); open(o,'a').write(json.dumps(r)+'\n')
