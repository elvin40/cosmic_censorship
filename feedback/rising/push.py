"""closest candidates: K=8 end states with K_c'>0 and small residual -> constrained (penalty 20) refinement K=12..28. st/push.jsonl"""
from search import *
def job(a):
    nm,u=a; o=dict(name=nm,rows=[]); u=np.array(u); signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError())); signal.alarm(900)
    try:
        for K_ in (8,12,16,20,28):
            s=G(K_,8*K_,True); u=pad(u,K_)
            if K_>8: u,tr,st=s.newton(u,it=40,pen=20.,norm=True)
            q=G(K_,12*K_,True).info(u); q.pop('rt'); z=np.hypot(u[:K_],u[K_:2*K_]); o['rows'].append(dict(q,K=K_,osz=s.osc(u),tail=float(z[-2:].max()/z.max()),u=u.tolist()))
    except (TimeoutError,FloatingPointError,ValueError,np.linalg.LinAlgError) as e: o['err']=type(e).__name__
    finally: signal.alarm(0)
    return o
if __name__=='__main__':
    L=[]
    for cl,sd in (('T',31),('L',23),('L',33),('L',44),('L',19)): x=[x for x in map(json.loads,open('st/%s.jsonl'%cl)) if x['sd']==sd][0]; L.append(('%s_%d'%(cl,sd),x['u']))
    with get_context('fork').Pool(3) as p,open('st/push.jsonl','a') as o:
        for r in p.imap_unordered(job,L): o.write(json.dumps(r)+'\n'); o.flush(); print(r['name'],r.get('err',''),'\n    '.join(['']+['K%d P %.4f e %.3f c %.2e raw %.1e rate min %.4f tail %.0e'%(z['K'],z['P'],z['am']/(1-z['am']),z['c'],z['r'],z['rmin'],z['tail']) for z in r['rows']]),flush=True)
