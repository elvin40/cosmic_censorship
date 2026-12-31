import json
R=[json.loads(l) for l in open('search.jsonl')]
print(len(R),'records; both grids resolved:',sum(all(r['chk']) for r in R))
bad=[(r['key'],a['N'],k,a[k]) for r in R for a in r['chk'] if a for k in ('RT','RP') if a[k][0]<1]+[(r['key'],a['N'],'TC',a['TCmin']) for r in R for a in r['chk'] if a and a['TCmin']<0]
print('values with RT<1, RP<1 or T_ss<0:',len(bad));[print('  ',b) for b in bad]
f=[r['chk'][1] for r in R if r['chk'][1]]
print('fine grid minima',{k:min(a[k][0] for a in f) for k in ('mT','mP','mC','RT','RP','Gd')},'TS',min(a['TSmin'] for a in f),'TC/S',min(a['TCmin'] for a in f),'L0 range',min(a['L0'] for a in f),max(a['L0'] for a in f))
for tg in ('mT','mP','mC'):
    for fr in (.4,.9,.99):
        q=[r for r in R if r['tg']==tg and r['f']==fr and r['chk'][0] and r['chk'][1]]
        if q:
            b=min(q,key=lambda r:r['chk'][1][tg][0]);print(tg,fr,'n',len(q),'best fine/coarse',b['chk'][1][tg],b['chk'][0][tg],b['key'],'min RT-1 %.2e RP-1 %.2e'%tuple(min(r['chk'][1][k][0] for r in q)-1 for k in ('RT','RP')))
