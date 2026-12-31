"""power-law cores p=(1+v)^(delta-1) cut at e^LR, and the core of logconvex/opt.jsonl, from weak to near threshold. log-convexity of T: X=T T''/T'^2 in sigma (>=1 iff log-convex)"""
from search import *
def rep(name,p,LR,N):
    V=np.exp(LR+5);v,vp=grid2(V,N,1.);h=hof(p,v);t=thr(v,vp,h,30)
    for f in (.01,.1,.3,.6,.9,.99,.999):
        s=f*t;o=quant(v,vp,h,s)
        if o is None: print(name,N,f,'unresolved');continue
        y=o['y'];S=o['Sy'];ok=(np.arange(len(y))>=6)&(y>.05)&(y<np.exp(LR+1.5))&(S>1e-3*np.max(S[6:]/y[6:])*y)
        Ts=s*o['T'][1]/2;Tss=o['TC']/4;q=dict(mT=(o['RT']-1)/np.log1p(S/y),RT=o['RT'],RP=o['RP'],RPm=(o['RP']-1)/o['L0'],X=np.where(Ts>1e-7*y,o['T'][0]*Tss/Ts**2,9),Tss=Tss/S)
        m={k:(float('%.5g'%np.min(np.where(ok,a,9e9))),float('%.3g'%y[np.argmin(np.where(ok,a,9e9))])) for k,a in q.items()};print(name,'N',N,'f',f,'L0 %.3g'%o['L0'],'cerr %.0e'%o['cerr'],m,flush=True)
if __name__=='__main__':
    for d in (.26,.32,.38):
        for LR in (12,20):
            for N in (601,1201): rep('delta=%g LR=%g'%(d,LR),lambda v:(1+v)**(d-1)*np.exp(-(v/np.exp(LR))**4),LR,N)
    r=min((json.loads(l) for l in open('../logconvex/opt.jsonl')),key=lambda r:r['chk'][1][0])
    for N in (601,1201): rep('opt core LR=%g'%r['LR'],prof(np.array(r['z']),r['LR'],'A'),r['LR'],N)
