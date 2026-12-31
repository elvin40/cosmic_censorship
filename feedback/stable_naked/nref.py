"""Refinement of the end states of newt.py: K=16, 24, 32. A solution must show residual c falling with K. nref.py -> nref.jsonl (resumable); without argument 'run' only the summary"""
from newt import *; import glob; from collections import Counter
KNOWN=[(3.44545,.38614,0,'1'),(7.69631,.66101,0,'2'),(11.3207,.7676,0,'3'),(3.94044,.54971,.51356,'drift')]
def ident(q,osc,tol=.02):
    for P,a,k,n in KNOWN:
        m=q['P']/P
        if abs(m-round(m))<tol*max(1,round(m)) and round(m)>0 and abs(q['am']-a)<.012 and abs(abs(q['kap'])-k)<.02: return n+' (period x%d)'%round(m)
    for a in (1/3,.57613,.6969,.7656,.8093): 
        if osc<.05 and abs(q['am']-a)<.01: return 'self-similar %.3f'%a
    if q['am']<.02: return 'flat'
    return None
def main():
    L=[]; C=Counter()
    for f in sorted(glob.glob('newt_*.jsonl')):
        for l in open(f):
            o=json.loads(l); cl=f[5]
            if 'q' not in o: C[cl,o['st'].split('(')[0][:26]]+=1; continue
            q=o['q']; osc=np.linalg.norm(o['u'][:-2]); i=ident(q,osc) if q['c']<.05 or osc<.05 else None; o['cl']=cl
            if i: C[cl,i]+=1; continue
            if not np.isfinite(q['c']) or q['c']>.05 or not 0<q['am']<.95 or osc<.05: C[cl,'residual > 0.05']+=1; continue
            C[cl,'refine']+=1; L.append(o)
    return L,C
if __name__=='__main__':
    L,C=main(); 
    for k,v in sorted(C.items()): print(k,v)
    L.sort(key=lambda o:o['q']['c']); fn='nref.jsonl'; R={(o['cl'],o['k']):o for o in map(json.loads,open(fn))} if os.path.exists(fn) else {}
    if len(sys.argv)>1:
        for o in L:
            if (o['cl'],o['k']) in R: continue
            u=np.array(o['u']); H=[]
            for K_,nt_ in ((16,96),(24,128),(32,160)):
                s=G(K_,nt_,False); u=pad(u,K_); signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError())); signal.alarm(500)
                try: u,tr,st=s.newton(u,it=30,norm=True); u,tr,st=s.newton(u,it=8); q=s.info(u); q.pop('rt'); H.append((K_,q['c'],q['P'],q['am'],q['kap'],st))
                except Exception as e: H.append((K_,'fail',type(e).__name__)); break
                finally: signal.alarm(0)
                if not q['c']<.05 or ident(q,np.linalg.norm(u[:-2])) or (K_==24 and H[-1][1]>.5*H[0][1]): break
            q=q if H[-1][1]!='fail' else o['q']; r=dict(cl=o['cl'],k=o['k'],m=o['m'],c0=o['q']['c'],H=H,id=ident(q,np.linalg.norm(u[:-2])) if H[-1][1]!='fail' else None,u=u.tolist()); R[o['cl'],o['k']]=r; open(fn,'a').write(json.dumps(r)+'\n'); print(r['cl'],r['k'],r['m'],'c0 %.1e'%r['c0'],H,r['id'],flush=True)
    print('refined',len(R),Counter(r['id'] for r in R.values()))
    for r in R.values():
        if not r['id']: print(r['cl'],r['k'],r['m'],'%.1e'%r['c0'],[tuple(round(x,5) if isinstance(x,float) else x for x in h) for h in r['H']])
