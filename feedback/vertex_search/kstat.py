import json,sys,numpy as np
for f in sys.argv[1:]:
    D=[json.loads(l) for l in open(f'runs/{f}.jsonl')]; print(f,len(D),'errors',sum('err' in d for d in D))
    D=[d for d in D if d.get('k')]; ed=np.arange(.35,1.95,.1)
    sym=all(abs(d['k0'][0]-d['k0'][1])<1e-9 for d in D)
    if sym:
        for a,b in zip(ed,ed[1:]):
            q=sorted([d for d in D if a<=d['k0'][0]<b],key=lambda d:d['m8'])
            if q: print(f'  kappa {a:.2f}-{b:.2f}: {len(q)} runs; three smallest m8:',' | '.join(f"{d['m8']:.1e} (k={d['k'][0]:.3f}, psi={d['psi']:.4f}, formula {.5*(1-d['k'][0])*(2-d['k'][0]):.4f}, amp={d['amp']:.2g})" for d in q[:3]))
    else:
        q=sorted(D,key=lambda d:d['m8'])[:25]
        for d in q: print('  ',d['seed'],f"m8={d['m8']:.1e} k0={np.round(d['k0'],3)} k={np.round(d['k'],3)} sum={sum(d['k']):.3f} psi={d['psi']:.4f} phase={d['phase']:.3f} amp={d['amp']:.2g} D={d['D']:.2g}")
