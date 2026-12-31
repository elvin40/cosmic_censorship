"""summary tables"""
import json,sys
for fn in('main.jsonl','perturb.jsonl'):
    try: D=[json.loads(l) for l in open(fn)]
    except FileNotFoundError: continue
    print(fn,'\nfam eps|p,A N res trapcone r_trap | AT(d) firstcone | eta.1 eta.5 b | SYbefore SYreg SYall (ball,shell,Yau) | m/mLY mumax | BMO a1 no/tr a2 no/tr | Khuri no/tr')
    for d in D:
        b1,b2=d['bmo_1'],d['bmo_2'];e='%g'%d['eps'] if 'eps' in d else '%g,%g'%(d['p'],d['A']);t=d['trap']
        print(d['fam'],e,d['N'],'%.0e'%d['res'],(t['cone'],'%.2g'%t['r']) if t else '-','| %.2f(%.2f)'%tuple(d['chr_max']),d['chr_first_cone'],'| %.2f %.2f %.2f'%(d['eta_d.1'],d['eta_d.5'],d['anluk_b'][0]),'|',*[' '.join('%.2f'%x for x in d['sy_'+k])+' ;' for k in('before','regular','all')],'| %.2f %.2f'%(d['m_over_mLY'],d['mumax_before']),'| %.2f/%.2f %.2f/%.2f'%(b1['notrap'],b1['trap'],b2['notrap'],b2['trap']),'| %.2f/%.2f'%(max(b1['khuri_notrap'],b2['khuri_notrap']),max(b1['khuri_trap'],b2['khuri_trap'])))
