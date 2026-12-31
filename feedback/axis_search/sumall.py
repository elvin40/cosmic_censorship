import summ
for b in 'CUWEG':
    try: D=summ.rows(b)
    except Exception: continue
    G=[d for d in D if 'm8' in d]; F=lambda d:min(d.get('m10',9),d['m8']); v=sorted(map(F,G)); print(b,'seeds',len(D),'err',sum('err' in d for d in D),'n8',len(G),'n10',sum('m10' in d for d in D),'<5e-3:',sum(x<5e-3 for x in v),'5e-3..2e-2:',sum(5e-3<=x<2e-2 for x in v))
    if b=='C': continue
    for d in sorted(G,key=F)[:14]: print('  ',d['seed'],int(d['tw']),[round(v,3) for v in d['k0']],[round(v,3) for v in d['k']] if d.get('k') else None,'n8 %.1e'%d['m8'],'n10 %.1e'%d['m10'] if 'm10' in d else '-','fine %.1e'%d.get('f10',d['f8']),'psi %.3f form %.3f D %.1e amp %.2f'%(d['psi'],abs(.5*(1-d['k0'][0])*(2-d['k0'][0])),d['D'],d['amp']))
