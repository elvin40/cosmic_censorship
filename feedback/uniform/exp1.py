import sys; from fields import *; from multiprocessing import Pool
FN='exp.jsonl'
J=[('sol2',None)]
for d in (.04,.025): J+=[('second d=%g'%d,('sec',d))]
for A_,b in ((1.5,.5),(.8,.5),(.4,.5)): J+=[('2freq A=%g p/q=%d/%d'%(A_,p,q),('twofreq',A_,b,p,q)) for p,q in ((2,1),(3,2),(5,3),(8,5),(13,8),(21,13))]
J+=[('slow A=%g f=%g'%(A_,f),('slow',A_,f)) for A_ in (1.,2.2) for f in (.5,1,2,3,4,6,8)]
J+=[('tri k2=%.3f P=%g'%(K,P),('tri',K**.5,P)) for K in (.2,1/3,.576) for P in (3.5,7,14,21,28,42)]
J+=[('modthr e=%g m=%d'%(e,m),('modthr',e,m)) for e in (.01,.05,.2) for m in (2,4,8)]
J+=[('word '+w,('word',w)) for w in ('a','aa','b','ab','aabb','aaabbb','abaab','abaababa','aaaab','aaaaaaab','abb','bbbba')]
J+=[('window seed=%d A=%g n=%d'%(s,A_,n),('window',s,A_,n)) for s,A_ in ((1,2.),(2,2.),(3,1.2)) for n in (1,2,3,5,8,11,14)]
def job(q):
    nm,a=q
    try:
        if a[0]=='sec': f,P=Bs(); return run(nm,f(grid(P,400)),P,d=a[1],L=60.)
        c,P,dr=globals()[a[0]](*a[1:]); return run(nm,c,P,dr,L=50. if 'A=0.4' not in nm else 40.)
    except Exception as e: return dict(name=nm,ok=False,err=repr(e)[:150])
if __name__=='__main__':
    done={json.loads(l)['name'] for l in open(FN)} if os.path.exists(FN) else set()
    with Pool(8) as p, open(FN,'a') as f:
        for r in p.imap_unordered(job,[j for j in J[1:] if j[0] not in done]): f.write(json.dumps(r)+'\n'); f.flush()
