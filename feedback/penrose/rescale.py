"""One-puncture samples that were negative at 28x28, recomputed after scaling the mass to 1 (margin is scale-invariant)."""
import json
from momentum import ev
print('  i   chi=J/mu1^2   P/mu1    margin at n=28(original)  n=40, 52, 64 (rescaled)')
for l in open('momentum.jsonl'):
    d=json.loads(l)
    if d.get('fut',{}).get('margin',1)<0:
        p=d['p']; m=p['mu1']; q=dict(mu1=1.,mu2=0.,J1=p['J1']/m**2,J2=0.,P1=p['P1']/m,P2=0.)
        print(d['i'],'%.4f %.4f %.3e |'%(q['J1'],q['P1'],d['fut']['margin']),*['%.4e'%ev(q,n,h)['fut']['margin'] for n,h in ((40,40),(52,52),(64,60))],flush=True)
