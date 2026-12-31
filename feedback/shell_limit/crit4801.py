"""third grid for the T_ss sign at 1-s/s*=1e-8. argv: profile"""
from crit import *
k=int(sys.argv[1]);cr=[json.loads(l) for l in open('crit.jsonl')];cr=[r['cr'] for r in cr if r['k']==k][0];e=1e-8;N=4801
v,vp=mix(300.,N,.3,cr,max(e**.374*.05,1e-5)*cr);h=hof(P[k],v);t=thr(v,vp,h,50);o=quant(v,vp,h,t*(1-e));y=o['y'];S=o['Sy'];ok=(np.arange(len(y))>=6)&(y<30)
print(k,N,e,{q:(float(np.min(np.where(ok,a,1e99))),float(y[np.argmin(np.where(ok,a,1e99))])) for q,a in dict(RT=o['RT'],RP=o['RP'],TC_S=o['TC']/S).items()},'cerr',o['cerr'],flush=True)
