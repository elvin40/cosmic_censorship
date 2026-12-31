"""continue the refinement of selected states of nref.jsonl (class,number) with many iterations. push.py CLASS NUMBER -> push_CLASSNUMBER.json"""
from nref import *
cl,k=sys.argv[1],int(sys.argv[2]); o=[r for r in map(json.loads,open('nref.jsonl')) if r['cl']==cl and r['k']==k][-1]; u=np.array(o['u']); H=[]
for K_,nt_,ym,it in ((16,96,.33,60),(16,96,.2,60),(24,128,.2,60),(32,160,.2,40)):
    s=G(K_,nt_,False,ym=ym); u=pad(u,K_)
    for norm in (True,False):
        u,tr,st=s.newton(u,it=it,norm=norm); q=s.info(u); rt=q.pop('rt'); H.append((K_,nt_,ym,norm,st,len(tr),q)); print(cl,k,K_,ym,norm,st,len(tr),'c %.2e r %.1e P %.6f a %.6f kap %.6f osc %.3f ym used %.3f sv %.1e'%(q['c'],q['r'],q['P'],q['am'],q['kap'],q['osc'],q['ym'],tr[-1][-1] if tr else 0),flush=True); json.dump(dict(H=H,u=u.tolist()),open('push_%s%d.json'%(cl,k),'w'))
