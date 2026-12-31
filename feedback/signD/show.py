import json,sys
R=[json.loads(l) for l in open('powers.jsonl')]
for r in R:
    if len(sys.argv)>1 and abs(r['d']-float(sys.argv[1]))>1e-9: continue
    print('%-14s d=%.3f a=%.3f r1=%.3f(arg %.1f) r2=%.3f r(P0)=%.3f'%(r['name'],r['d'],r['a'],r['r1'],r['arg1'],r['r2'],r['r0']))
    for be in (0.,.6,.9):
        q=[o for o in r['res'] if o['beta']==be]; print('   b=%.1f ess %.3f | '%(be,q[0]['ess'])+' '.join('n%d G%.3f T%.3f %s%s/%s'%(o['n'],o['G'],o['T'],'+-'[o['D+']<0],'+-'[o['D-']<0],'+-'[o['Dn']<0]) for o in q))
