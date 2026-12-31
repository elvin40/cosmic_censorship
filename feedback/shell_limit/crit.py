"""near-critical amplitudes: RT, RP, TC for y on both sides of the critical label. grid clustered at the critical label. argv: profile index. checkpoint crit.jsonl"""
from search import *;from crit_grid import mix
P={0:lambda v:np.exp(-((v-1)/.3)**2),1:lambda v:np.exp(-((v-.6)/.2)**2)-.8*np.exp(-((v-1.2)/.2)**2),2:lambda v:np.cos(5*v)*np.exp(-v**2),3:lambda v:np.exp(-((v-.3)/.1)**2)+.15*np.exp(-((v-3)/1.)**2),4:lambda v:-np.exp(-((v-.3)/.1)**2)+.15*np.exp(-((v-3)/1.)**2)}
if __name__=='__main__':
    k=int(sys.argv[1]);p=P[k];V=300.;v,vp=grid2(V,601,.3);h=hof(p,v);t=thr(v,vp,h,30);cr=1.
    for e in (1e-2,1e-4,1e-6):   # locate critical label: ray with the largest K at arrival
        E=go(v,vp,t*(1-e)*h,jump=1e9)[1];K=Klog(E,vp[::2])[0];cr=v[::2][int(np.nanargmax(K[:-2]))]
        v,vp=mix(V,1201,.3,cr,e**.374*.1*cr);h=hof(p,v);t=thr(v,vp,h,48)
    for N in (1201,2401):
        for e in 10.**-np.arange(1,8.01,.25):
            v,vp=mix(V,N,.3,cr,max(e**.374*.05,1e-5)*cr);h=hof(p,v);t=thr(v,vp,h,50);o=quant(v,vp,h,t*(1-e))
            if o is None: print(k,N,e,'unresolved',flush=True);continue
            y=o['y'];S=o['Sy'];ok=(np.arange(len(y))>=6)&(y<30);r=dict(k=k,N=N,e=float(e),cr=float(cr),t=float(t),cerr=o['cerr'],L0=o['L0'])
            for q in ('RT','RP','Gd','TS'):
                f=np.where(ok&np.isfinite(o[q]),o[q],1e9);j=f.argmin();r[q]=[float(f[j]),float(y[j])]
            f=np.where(ok,o['TC']/S,1e99);j=f.argmin();r['TC/S']=[float(f[j]),float(y[j])]
            r['late']={str(a):[float(np.interp(a*cr,y,o[q] if o[q].ndim<2 else o[q][0])) for q in ('T','P','RT','RP')] for a in (.9,1.01,1.1,1.5,3,8)}
            open('crit.jsonl','a').write(json.dumps(r)+'\n');print(k,N,'%.1e'%e,{q:np.round(r[q],4).tolist() for q in ('RT','RP','Gd','TC/S')},'cerr %.0e'%o['cerr'],'late RT,RP',[tuple(np.round(r['late'][a][2:],2)) for a in r['late']],flush=True)
