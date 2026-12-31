import json
f=lambda x:' - ' if x is None else '%.2f'%x
for l in sorted(open('survey.jsonl')):
    r=json.loads(l); 
    print('%-14s d%.3f a%.3f mu%.2f th%.2f w%.1f CE%.2f r1 %.3f r2 %.2f G2 %.3f'%tuple(r[k] for k in ('name','d','a','supmu','supth','supw','CE','r1','r2','G2')))
    for t in ('c0','G'):
        o=r[t]
        if o: print('    %s c=%.3f cnt %d nreal %d kap %s sv %s HS %.1f'%(t,o['c'],o['count'],o['nreal'],' '.join('%.2f%+.2fi'%tuple(k) for k in o['kappa'][:4]),' '.join('%.2f'%x for x in o['sv'][:4]),o['HS']),'| h: g%.2f t%.2f s%.2f p%.2f %s %s | D: g%.2f t%.2f s%.2f p%.2f %s %s'%tuple(sum([[o[k]['g'],o[k]['tau'],o[k]['sigma'],o[k]['p'],f(o[k]['lam']),f(o[k]['comp'])] for k in 'hD'],[])))
