import json,sys,collections,numpy as np
def cls(d):
    if 'err' in d: return 'error/no seed'
    m=d.get('m10',d.get('m8'))
    if m is None: return 'stalled n=6'
    if d['psi']<1e-2 and d['amp']<1e-2: return 'flat' if m<3e-3 else 'flat?(unconverged)'
    if m>3e-3: return 'unconverged'
    if abs(d['psi']*np.cos(d['phase'])-2/9)<2e-3 and d['D']<2e-2: return 'Kasner' if d['phase']<.03 else 'g_eps'
    for p,n in ((.26203,'g_2'),(.27310,'g_3')):
        if abs(d['psi']-p)<2.5e-3 and d['phase']<.02: return n
    return 'OTHER'
if __name__=='__main__':
    for f in sys.argv[1:]:
        D=[json.loads(l) for l in open(f'runs/{f}.jsonl')]; c=collections.Counter(map(cls,D)); print(f,len(D),dict(c),'mean time %.1f'%np.mean([d.get('t',0) for d in D]))
        for d in D:
            if cls(d) in ('OTHER','unconverged','flat?(unconverged)'): print('  ',cls(d),d['seed'],' '.join(f'{k}={d[k]:.3g}' for k in ('k','c','al','A0','psi0','m6','m8','m10','f10','psi','phase','D','amp','q') if k in d))
