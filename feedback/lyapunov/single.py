"""Single entropy-type features: smaller of the shares (up, down) of the variation, on increments of fixed stride (search2). 0 = monotone."""
from search2 import *
n0=len(NAMES)
def sh(o,i): d=dX(o); d=d[abs(d).max(1)<20][:,i]; d=d[abs(d)>2*max(noise[i],1e-4)]; return (d[d>0].sum()/abs(d).sum() if len(d)>2 else np.nan)
for i in range(n0,len(N)):
    r={f:np.array([sh(o,i) for o in v]) for f,v in O.items()}; m=lambda a:np.minimum(a,1-a); al=np.concatenate([r[f] for f in ('rand','near','scales')]); al=al[~np.isnan(al)]
    L=[o['X'][:,i] for o in O['homo']]; ret=max(abs(x[-1]-x[0])/np.ptp(x) for x in L)
    print('%-34s'%N[i],' '.join('%.3f/%.3f'%(np.nanmedian(m(r[f])),np.nanmax(m(r[f]))) for f in ('rand','near','scales')),'loops %.3f'%np.nanmin(m(r['homo'])),'| up %d down %d'%((al>.5).sum(),(al<.5).sum()),'| excursion over a period of echoing 1, (2,1): %.2f %.2f | loops: |end-start|/excursion max %.3f'%(np.ptp(PX['1'][:,i])/sc[i],np.ptp(PX['(2,1)'][:,i])/sc[i],ret))
