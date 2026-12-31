from ext import *; from multiprocessing import get_context
h={('HT_%d'%x['sd']):x for x in map(json.loads,open('st/HT.jsonl')) if 'u' in x}
def job(a):
    n,nt,e0,n1=a; u=np.array(h[n]['u']); s=G(8,nt,True,cfl=.8); q=s.info(u); w,E=ext(s,u,e0,rtol=1e-8,n1=n1); return '%s nt %d eta0 %.3f series %d: e %.2f rate min %.4f | %s eta %.2e max mu %.4f'%(n,nt,e0,n1,q['am']/(1-q['am']),q['rmin'],w,E[-1][0] if E else 0,max([(1-y[3]/y[2]).max() for _,y in E],default=0))
if __name__=='__main__':
    J=[(n,nt,e,n1) for n in ('HT_0','HT_25','HT_6') for nt,e,n1 in ((128,.004,12),(192,.004,12),(192,.01,14),(256,.004,10))]
    with get_context('fork').Pool(3) as p:
        for r in p.imap(job,J): print(r,flush=True)
