"""refine.py: end states with small normalised residual -> K=12,16,24,32. st/ref_<class>_<seed>.json, finished ones are skipped. args: cmax nproc [CLASS:seed,...]"""
from search import *; import glob
def go2(a):
    name,u,alt,Ks=a; f='st/ref_%s.json'%name; o=[]
    if os.path.exists(f): return name,json.load(open(f))
    u=np.array(u)
    for K_,nt_ in Ks:
        s=G(K_,nt_,alt); t=time.time(); u=pad(u,K_); signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError())); signal.alarm(900)
        try:
            u,tr,st=s.newton(u,it=30,norm=True); u,tr2,st=s.newton(u,it=8); q=s.info(u); q.pop('rt')
        except (Exception,) as e: o.append(dict(K=K_,st='fail '+type(e).__name__)); break
        finally: signal.alarm(0)
        z=np.hypot(u[:K_],u[K_:2*K_]); q['tail']=float(z[-2:].max()/z.max()); o.append(dict(K=K_,st=st,q=q,u=u.tolist(),t=round(time.time()-t),sv=tr2[-1][-1] if tr2 else None))
        if q['c']>.05 and K_>8 or q['am']<1e-3: break
    json.dump(o,open(f,'w')); return name,o
if __name__=='__main__':
    KA=((12,64),(16,96),(24,128),(32,160)); L=[]
    for cl in 'NT NR NL ND NE CT CD HT HD T L D E'.split():
        if not os.path.exists('st/%s.jsonl'%cl): continue
        for l in open('st/%s.jsonl'%cl):
            x=json.loads(l)
            if 'q' not in x: continue
            q=x['q']; alt=len(x['u'])and cl[-1] in 'TRL'; amp=np.linalg.norm(x['u'][:-2])
            if q['c']<float(sys.argv[1]) and q['am']>.05 and amp>.02 and x['osz']<7 and not(abs(q['P']-3.44545)<1e-3): L.append((q['c'],cl+'_%d'%x['sd'],x['u'],alt,KA))
    L.sort(key=lambda z:z[0]); print(len(L),'states')
    if len(sys.argv)>3: L=[z for z in L if z[1] in sys.argv[3].split(',')]
    with get_context('fork').Pool(int(sys.argv[2])) as P:
        for name,o in P.imap(go2,[z[1:] for z in L]):
            print(name,' | '.join('K%d %s c %.1e P %.6f a %.6f k %.6f min %.3f tail %.0e %ds'%(z['K'],z['st'],z['q']['c'],z['q']['P'],z['q']['am'],z['q']['kap'],z['q']['rmin'],z['q']['tail'],z['t']) if 'q' in z else 'K%d %s'%(z['K'],z['st']) for z in o),flush=True)
