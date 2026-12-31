import sys; sys.argv=[sys.argv[0]]
from trap import *; from multiprocessing import get_context
def job(a):
    nm,u,i,nt,cfl=a; sp,xm,m=data(np.array(u),nm!='new',i,nt,cfl); o=[]
    for xm2 in (min(xm,1.5),1.1):
        v,vp=clus(xm2,6401,1.,.01,.3); A,E,C,T,last,n=go(v,vp,sp(v),trap=True); o.append('xmax %.2f '%xm2+('trapped label %.4f t=%.2f err %.0e'%(v[int(T[1])],-np.log(T[2]),T[5]) if np.isfinite(T[0]) else 'none: last center label %.4f max mu %.3f'%(v[max(last,0)],np.nanmax(C[:,4]))))
    return '%s phase %.2f data nt %d cfl %.1f: '%(nm,i,nt,cfl)+' ; '.join(o)
if __name__=='__main__':
    ue=json.load(open('st/ref_E_28.json'))[-1]['u']; h={('HT_%d'%x['sd']):x['u'] for x in map(json.loads,open('st/HT.jsonl')) if 'u' in x}
    J=[('new',ue,i,nt,c) for i in (0.,.5) for nt,c in ((96,1.2),(192,.6))]+[(n,h[n],i,nt,c) for n,i in (('HT_0',.75),('HT_25',.25)) for nt,c in ((48,1.2),(96,.8),(160,.5))]
    with get_context('fork').Pool(3) as p:
        for r in p.imap(job,J): print(r,flush=True)
