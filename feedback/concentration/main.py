"""families x amplitudes; one json line per run in main.jsonl (skip if done)"""
import sys,json,os,time
from crit_lib import *;from crit_copy import thr,cray
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
FAM={'one pulse':(4.5,lambda v:v*G(v,1.2,.35)),'pulse pair':(5.2,lambda v:G(v,1.,.3)-.55*G(v,2.2,.5)),'wave packet':(5.,lambda v:np.sin(6*v)*G(v,1.5,.6))}
EPS=[1e-1,1e-2,1e-4,1e-6,-1e-2,-1e-4,-1e-6,-1e-9]
OUT='main.jsonl';done={(d['fam'],d['eps'],d['N']) for d in map(json.loads,open(OUT))} if os.path.exists(OUT) else set()
f9=lambda x:None if x is None else [float('%.5g'%z) for z in np.atleast_1d(x)]
def evaluate(F,sl=True):
    """all criteria. 'before' = cones earlier than the first cone with a sphere r_v<=0 (all cones if none)"""
    H,iT=F['H'],F['iT'];up=min(iT,H);C=cones(F,up);d={}
    d['trap']=None if iT>=H else dict(cone=iT,r=float(F['r'][iT,F['jT']]),v=float(F['v'][F['jT']]),u=float(F['v'][iT]))
    d['mumax_before']=float(np.nanmax(np.where(F['act'][:up],F['mu'][:up],0)))
    i=int(np.argmax(C[:,0]));fi=np.flatnonzero(C[:,0]>=1);d['chr_max']=f9([C[i,0],C[i,1]]);d['chr_first_cone']=int(fi[0]) if len(fi) else None
    if len(fi) and iT<H:
        o=C[fi[0]];d['chr_first']=dict(u=float(F['v'][fi[0]]),delta=float(o[1]))
    d['anluk_b']=f9(C[int(np.argmax(C[:,2])),2:4]);d['eta_d.1']=float(C[:,4].max());d['eta_d.5']=float(C[:,5].max())
    ib=np.zeros_like(F['act']);ib[:up]=1
    for n,ok in(('before',F['act']&ib),('regular',F['reg']),('all',F['act'])): d['sy_'+n]=f9(schoen_yau(F,ok)[:3])
    with np.errstate(all='ignore'): q=F['mu']/2/(1-np.sqrt(1-F['mu']))
    d['m_over_mLY']=float(np.nanmin(np.where(F['act']&ib&(F['mu']>1e-3),q,1)))
    if sl:
        for al in(1.,2.):
            S=slices(F,al,3,.1);nt=[s for s in S if s[9]<0];tr=[s for s in S if s[9]>=0]
            g=lambda L,k:f9(max((s[k] for s in L),default=0))[0]
            d['bmo_%g'%al]=dict(notrap=g(nt,1),trap=g(tr,1),n=[len(nt),len(tr)],khuri_notrap=g(nt,5),khuri_trap=g(tr,5))
    return d
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 1201;st=max(2,2*((N-1)//800))
    for n in FAM:
        if all((n,e,N) in done for e in EPS): continue
        R,f=FAM[n];c,mk=cray(R,f,last=1e-8)
        for e in EPS:
            if (n,e,N) in done: continue
            t=time.time();v,vp=mk(abs(e))(N);s=thr(v,vp,f(v));F=run(v,vp,s*(1+e)*f(v),jump=1e9 if e<0 else .7,st=st);d=dict(fam=n,eps=e,N=N,thr=s,cray=float(c),res=float(np.nanmax(F['C'][:min(F['iT'],F['H'])*st//2,8])),last=int(F['last']))
            d.update(evaluate(F));d['t']=time.time()-t
            with open(OUT,'a') as o:o.write(json.dumps(d)+'\n')
            print(json.dumps(d),flush=True)
