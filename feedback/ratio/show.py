import json,sys
R={}
for l in open('results.jsonl'): r=json.loads(l);R[r['line'],r['eps'],r['N']]=r
E=sorted({k[1] for k in R},reverse=True);Ns=sorted({k[2] for k in R});print('errors',[(k,r.get('error')) for k,r in R.items() if 'rho' not in r][:20])
for e in E:
    for N in Ns:
        T=sorted([r for k,r in R.items() if k[1]==e and k[2]==N and 'rho' in r],key=lambda r:-r['rho'])
        if not T: continue
        print('eps %g N %d n %d median %.2e PK max %.3g PW max %.3g gron2 max %.3g'%(e,N,len(T),T[len(T)//2]['rho'],max(r['PK'] for r in T),max(r['PW'] for r in T),max(r['gron2'] for r in T)))
        for r in T[:int(sys.argv[1])]:
            o=[R.get((r['line'],e,M),{}).get('rho',-1) for M in Ns];print('   %-18s'%r['line'],' '.join('%.4g'%x for x in o),'| v %.3f y/v %.3f cells %d r/v %.3g mu %.2g K %.3g/%.3g Kmax %.3g end %.3g v* %s'%(r['v'],r['y']/r['v'],r['cells'],r['r_v'],r['mu'],r['Kthere'],r['Kc'],r['Kmax'],r['endrho'],r['vstar'] and '%.3f'%r['vstar']))
