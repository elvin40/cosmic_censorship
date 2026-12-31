"""rising states near solutions 2,3,4 (refc.jsonl): rate on finer grids, exterior; for 4: further constrained steps and then Newton without the constraint"""
from ext import *; from gen import pad
R={x['name']:x for x in map(json.loads,open('st/refc.jsonl'))}
def chk(n,u,K,ex=True):
    for nt in (8*K,12*K):
        q=G(K,nt,True).info(u); am=q['am']; print(n,'nt',nt,'P %.4f <a> %.5f e %.3f c %.3e rate min %.5f amax %.4f'%(q['P'],am,am/(1-am),q['c'],q['rmin'],q['amax']),flush=True)
    if ex:
        for nt,e0,rt,n1 in ((8*K,.004,1e-8,12),(8*K,.01,1e-9,14)): w,E=ext(G(K,nt,True),u,e0,rtol=rt,n1=n1); m=[(1-y[3]/y[2]).max() for _,y in E]; print('   exterior',w,'eta %.1e max mu %.4f last %.4f'%(E[-1][0],max(m),m[-1]) if E else '',flush=True)
if __name__=='__main__':
    if sys.argv[1]=='chk':
        for n in ('known4','known2','known3'): z=R[n]['rows'][-1]; chk(n,np.array(z['u']),z['K'])
    else:
        u=np.array(R['known4']['rows'][-1]['u']); f='st/near4.json'; o=[]
        s=G(20,128,True); v,tr,st=s.newton(u,it=40,norm=True); print('free Newton from the rising state:',st,[float('%.1e'%x[0]) for x in tr][:12],flush=True); chk('  end',v,20,False); o.append(v.tolist()); json.dump(o,open(f,'w'))
        for K in (24,28): s=G(K,8*K,True); u=pad(u,K); u,tr,st=s.newton(u,it=25,pen=20.,norm=True); print('constrained K',K,st,flush=True); chk('  ',u,K,False); o.append(u.tolist()); json.dump(o,open(f,'w'))
