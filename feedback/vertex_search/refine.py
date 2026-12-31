"""Rerun flagged seeds with more iterations and n=6,8,10,12,14; also invariants for identification."""
from searchB import *; from stat_ import cls
def chain(tag,sd,twist,cache={},ns=(6,8,10,12)):
    for n in ns:
        if (n,twist) not in cache: cache[n,twist]=Solver(n,twist)
    f=f'runs/sol/{tag}_{sd}.npy'; S=cache[6,twist]; info=dict(tag=tag,seed=sd,m=[],f=[],psi=[],phase=[],D=[],amp=[])
    if os.path.exists(f):
        c=np.load(f); n0=[n for n in ns if cache[n,twist].B.N==len(c)][0]
    else:
        rng=np.random.default_rng(sd); A0=float(np.exp(rng.uniform(np.log(.05),np.log(.5)))) if rng.random()<.5 else 0.
        c,_=seedB(S,rng,twist); n0=6
        if A0>0: c,h=S.newton(c,it=40,stall=8,extra=Pin(S,A0))
    prev=cache[n0,twist]
    for n in ns:
        if n<n0: continue
        T=cache[n,twist]; c=lift(prev,T,c) if T is not prev else c; c,h=T.newton(c,it=80,stall=20); prev=T; s=summary(T,c)
        info['m'].append(float('%.3g'%h[-1])); info['f'].append(float('%.3g'%T.fine(c))); [info[k].append(float('%.5g'%s[k])) for k in ('psi','phase','D','amp')]
        if h[-1]>.05: break
    return info,prev,c
if __name__=='__main__':
    for tag in sys.argv[1:]:
        done={(d['tag'],d['seed']) for d in map(json.loads,open('runs/refine.jsonl'))} if os.path.exists('runs/refine.jsonl') else set()
        for d in map(json.loads,open(f'runs/{tag}.jsonl')):
            if cls(d) in ('OTHER','unconverged','flat?(unconverged)') and (tag,d['seed']) not in done:
                try: i,S,c=chain(tag,d['seed'],tag.endswith('1')); np.save(f'runs/sol/ref_{tag}_{d["seed"]}.npy',c)
                except Exception as e: i=dict(tag=tag,seed=d['seed'],err=repr(e)[:80])
                print(json.dumps(i),flush=True); open('runs/refine.jsonl','a').write(json.dumps(i)+'\n')
