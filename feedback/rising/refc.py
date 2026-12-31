"""Constrained minimisation (dK_c/dU>=0, penalty 20) refined in K, free period. Starts: best constrained states of CT, CD. st/refc.jsonl"""
from search import *
def job(a):
    nm,u,alt=a; o=dict(name=nm,alt=alt,rows=[]); u=np.array(u); signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError())); signal.alarm(1300)
    try:
        for K_,nt_ in ((12,96),(16,128),(20,160)):
            s=G(K_,nt_,alt); u=pad(u,K_)
            for p in (3.,20.): u,tr,st=s.newton(u,it=30,pen=p,norm=True)
            q=G(K_,3*nt_//2,alt).info(u); q.pop('rt'); z=np.hypot(u[:K_],u[K_:2*K_]); o['rows'].append(dict(q,K=K_,st=st,osz=s.osc(u),tail=float(z[-2:].max()/z.max()),u=u.tolist()))
    except (TimeoutError,FloatingPointError,ValueError,np.linalg.LinAlgError) as e: o['err']=type(e).__name__
    finally: signal.alarm(0)
    return o
if __name__=='__main__':
    f='st/refc.jsonl'; done={json.loads(l)['name'] for l in open(f)} if os.path.exists(f) else set(); L=[]
    for cl in ('CT','CD'):
        X=sorted([x for x in map(json.loads,open('st/%s.jsonl'%cl)) if 'q' in x and x['q']['am']>.05 and x['osz']>.05],key=lambda x:x['q']['c'])[:4]; L+=[(cl+'_%d'%x['sd'],x['u'],cl=='CT') for x in X]
    v=np.load('../third/sol/p4_L_24_K24.npz')['u']; ref=lambda f,i:json.load(open('st/ref_%s.json'%f))[i]['u']
    L=[('known2',np.load('st/known2.npz')['u'].tolist(),True),('known3',ref('HT_22',1),True),('known4',np.r_[v[:-1],0,v[-1]].tolist(),True),('new',ref('E_28',0),False),('known1',np.load('st/known1.npz')['u'].tolist(),True)]+[l for l in L if l[0] in ('CD_37','CD_15','CD_40')]
    with get_context('fork').Pool(3) as p,open(f,'a') as o:
        for r in p.imap_unordered(job,[l for l in L if l[0] not in done]): o.write(json.dumps(r)+'\n'); o.flush(); print(r['name'],r.get('err',''),' | '.join('K%d P %.3f a %.3f k %.3f c %.3f min %.3f osz %.2f tail %.0e'%tuple(z[k] for k in ('K','P','am','kap','c','rmin','osz','tail')) for z in r['rows']),flush=True)
