import json
R=[json.loads(l) for l in open('crit.jsonl')]
for k in range(5):
    for N in (1201,2401):
        q=sorted([r for r in R if r['k']==k and r['N']==N],key=lambda r:-r['e'])
        f=lambda a,b:next(('%.0e'%r['e'] for r in q if r[a][0]<b),'none')
        ok=[r for r in q if r['e']>1.7e-6]
        print(k,N,'down to %.0e'%q[-1]['e'],'first e with RT<1:',f('RT',1),' TC<0:',f('TC/S',0),' Gd<0:',f('Gd',0),' RP<1:',f('RP',1),'| e>=2e-6 minima RT %.4f RP %.4f Gd %.4f TC/S %.3f'%tuple(min(r[a][0] for r in ok) for a in ('RT','RP','Gd','TC/S')))
