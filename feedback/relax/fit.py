"""Bounds for f/(p-p*) and the periodic part. usage: fit.py ; reads scan_*.jsonl, writes fit.json. gamma=1/2.6741, period in log(delta) = 1.72267/gamma."""
import json,glob,os,re,numpy as np
D=os.path.dirname(os.path.abspath(__file__));g=1/2.6741;P=1.72267/g;res={}
def ana(d,q,lo,hi):
    m=(d<hi)&(d>lo)&np.isfinite(q);x=np.log(d[m]);y=np.log(q[m]);k=np.arange(1,4)
    if m.sum()<10: return None
    B=np.column_stack([np.ones_like(x),x]+[f(2*np.pi*j*x/P) for j in k for f in(np.cos,np.sin)])
    c,*_=np.linalg.lstsq(B,y,rcond=None);r=y-B@c;t=np.linspace(0,P,400)
    G=lambda s:sum(c[2*j]*np.cos(2*np.pi*j*s/P)+c[2*j+1]*np.sin(2*np.pi*j*s/P) for j in k)
    dG=np.gradient(G(t),t);dl=np.diff(y)/np.diff(x)
    return dict(n=int(m.sum()),ratio_min=float(np.exp((y-x)).min()),ratio_max=float(np.exp(y-x).max()),slope=float(c[1]),rms=float(r.std()),half_wiggle=float(np.ptp(G(t))/2),dlogf_min=float(1+dG.min()),dlogf_max=float(1+dG.max()),fd_min=float(dl.min()),fd_max=float(dl.max()))
if __name__=='__main__':
    for fn in sorted(glob.glob(D+'/scan_*.jsonl')+glob.glob(D+'/late_*.jsonl')):
        q=[json.loads(l) for l in open(fn)];nm=re.search('[a-z]+_([a-z]+_[0-9]+).jsonl',fn)[1]+(' late' if 'late_' in fn else '')
        for side,key in(('-','Rmax'),('+','MV'),('+','Mlast')):
            z=sorted([(s['d'],s[key]) for s in q if s['side']==side and s.get(key)],reverse=True)
            if len(z)<10: continue
            d,v=np.array(z).T;f=v**(-1/(2*g)) if side=='-' else v**(1/g)
            a=ana(d,f,8e-11,(1.1e-6 if 'late' in nm else 1.1e-5) if 'many' in nm else 1.1e-2);a and '3201' in nm and [a.pop(k) for k in('half_wiggle','dlogf_min','dlogf_max','rms')];res[nm+' '+key]=a;print(nm,key,{k:(round(u,4) if isinstance(u,float) else u) for k,u in (a or {}).items()})
    json.dump(res,open(D+'/fit.json','w'),indent=1)
    print('pointwise |log f(3201)/f(1601)|, delta in [8e-11, 1.1e-2] (many: 1.1e-5): max, median, n')
    for fam in('gauss','compact','many','mixed'):
        for side,key,nm in(('-','Rmax','scan'),('-','Rmax','late'),('+','MV','scan'),('+','Mlast','scan')):
            a,b=[{q['i']:q for q in map(json.loads,open(p)) if q['side']==side and q.get(key)} if os.path.exists(p) else {} for p in(D+f'/{nm}_{fam}_{N}.jsonl' for N in(1601,3201))]
            e=[abs(np.log(a[i][key]/b[i][key]))*(1/(2*g) if side=='-' else 1/g) for i in a if i in b and 8e-11<a[i]['d']<(1.1e-5 if fam=='many' else 1.1e-2)]
            if e: print(fam,nm,key,'%.4f %.4f %d'%(max(e),np.median(e),len(e)))
