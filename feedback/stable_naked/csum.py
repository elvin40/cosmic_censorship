import json,numpy as np
D={}
for l in open('census.jsonl'):
    o=json.loads(l); D[o['k']]=o
if __name__=='__main__':
    for name,S in (('random, x in 1.02..30',[o for k,o in D.items() if k<200000]),('near threshold, x-1 in 1e-5..0.1',[o for k,o in D.items() if k>=200000])):
        fail=[o['k'] for o in S if not (o.get('N1201') and o.get('N2401'))]; T=[o for o in S if o['k'] not in set(fail)]
        if not T: continue
        e=np.array([[o[n]['sl'][3] if o[n]['sl'][3] is not None else np.nan for n in ('N1201','N2401')] for o in T]); f=np.array([[o['N2401']['e'],o['N2401']['range'],o['N2401']['Kmax']] for o in T])
        out=[(o['k'],round(o['x'],5),[round(q,3) if q else q for q in o['N2401']['sl']],round(o['N2401']['range'],1)) for o,q in zip(T,e) if not (abs(q-.5)<.06).all()]
        tr=np.array([o['N2401']['trap'][1]/o['N2401']['V'] if o['N2401']['trap'] else np.nan for o in T])
        print(name,'| runs',len(S),'not analysed',len(fail),fail[:60],'\n  late slope e (two grids): median %.4f %.4f, range %.3f..%.3f; |e-1/2|<0.06 on both grids: %d of %d'%(*np.nanmedian(e,0),np.nanmin(e),np.nanmax(e),len(T)-len(out),len(T)),'| median range of -log(V-y): %.1f'%np.median(f[:,1]),'\n  no trapped sphere: %d; label of first trapped sphere / V: quantiles'%np.isnan(tr).sum(),np.round(np.nanquantile(tr,[0,.05,.5,.95,1]),2),'\n  exceptions',out)
