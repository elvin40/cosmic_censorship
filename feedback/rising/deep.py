"""last push: matching at y=.28 with accurate extrapolation (yc=3e-6, order 28), from the closest rising candidate; with and without the constraint. st/deep.jsonl"""
from search import *
class D(G):
    def lines(s,u):
        L=s.march(u[:,None],[90],keep=True); w=np.array([q[0] for q in L]); X=np.array([q[1][0][:,0] for q in L]); y=(1-X/X[-1]).max(1)
        if not np.isfinite(y).all() or X.max()>1e6: raise FloatingPointError('no cone')
        s.ymc=.28; return w[np.argmax(y<=.28)],w[np.argmax(y<=s.yc)]
def job(a):
    nm,u,pen,Ks=a; o=dict(name=nm,rows=[]); u=np.array(u); signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError())); signal.alarm(1500)
    try:
        for K_ in Ks:
            s=D(K_,8*K_,True,oC=28,yc=3e-6); u=pad(u,K_); u,tr,st=s.newton(u,it=30,pen=pen,norm=True); q=D(K_,12*K_,True,oC=28,yc=3e-6).info(u); q.pop('rt'); o['rows'].append(dict(q,K=K_,st=st,osz=s.osc(u),u=u.tolist())); print(nm,'K%d %s P %.4f e %.3f c %.2e raw %.1e rate min %.4f it %d'%(K_,st,q['P'],q['am']/(1-q['am']),q['c'],q['r'],q['rmin'],len(tr)),flush=True)
    except (TimeoutError,FloatingPointError,ValueError,np.linalg.LinAlgError) as e: o['err']=type(e).__name__; print(nm,o['err'],flush=True)
    finally: signal.alarm(0)
    return o
if __name__=='__main__':
    P={x['name']:x['rows'][-1]['u'] for x in map(json.loads,open('st/push.jsonl')) if x['rows']}; R={x['name']:x['rows'][-1]['u'] for x in map(json.loads,open('st/refc.jsonl')) if x['rows']}
    J=[('L_33 rising',pad(np.array(P['L_33']),12),20.,(12,16)),('L_33 free',pad(np.array(P['L_33']),12),0.,(12,16)),('known2 rising',R['known2'],20.,(12,16)),('known4 rising',R['known4'],20.,(16,)),('known3 rising',R['known3'],20.,(12,16)),('known1 rising',R['known1'],20.,(12,16))]
    with get_context('fork').Pool(3) as p,open('st/deep.jsonl','a') as o:
        for r in p.imap_unordered(job,J): o.write(json.dumps(r)+'\n'); o.flush()
