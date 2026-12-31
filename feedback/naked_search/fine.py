"""The zooms that are still open at 1601 rays: repeated at 3201 rays on one interval each. Prints the relative width of {D > d} for increasing d."""
from search import *
import dn
for nm,k,a,b in [x for x in (('chirp',8,.526,.531),('cascade',3,.785,.792),('cascade',14,-.475,-.463),('cascade',5,-.02,.02),('plateau',17,1.0292015,1.0292025),('ctwo',12,1.3600,1.3627)) if not os.path.exists(D_+'/fine.jsonl') or f'"{x[0]}", "k": {x[1]},' not in open(D_+'/fine.jsonl').read()]:
    L=[json.loads(l) for n_ in (801,1601) if os.path.exists(f'{D_}/{nm}_{n_}.jsonl') for l in open(f'{D_}/{nm}_{n_}.jsonl')];L=[x for x in L if x['k']==k];o=L[0];q,fam,st,_=ALL[nm](k);q.update(o['q'])
    pk=max((p for x in L for p in x['peaks'] if a<=p['p']<=b),key=lambda p:p['D']);V=pk['V']
    dn.AUX[0]=(0.,q['rho']) if 'rho' in q else ((V,.02) if nm!='cascade' else (.4*0+V,.3*np.exp(-q['Din']/1.6)))
    p,g,D,S,H=zoom(fam,a,b,V,N=3201,R=8.,stages=3,e0=.005 if nm!='plateau' else .02,wmin=1e-13,ymin=.6*V if nm=='plateau' else 0.)
    S.sort();w={}
    for d in np.arange(np.floor(S[0][1])+1,D,1.):
        z=[x[0] for x in S if x[1]>d];w[float(d)]=float((max(z)-min(z))/(b-a)) if len(z)>1 else None
    r=dict(name=nm,k=k,p=p,D=D,conv=[round(h[3],2) for h in H],width_over_interval=w,law=fitlaw(S,p));print(json.dumps(r),flush=True);open(D_+'/fine.jsonl','a').write(json.dumps(r)+'\n')
