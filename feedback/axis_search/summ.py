import json,sys,numpy as np
def rows(b):
    return [json.loads(l) for l in open(f'runs/{b}.jsonl')]
if __name__=='__main__':
    for b in sys.argv[1:]:
        D=rows(b); G=[d for d in D if 'm8' in d]; F=lambda d:d.get('m10',d['m8'])
        print(b,'seeds',len(D),'no seed',sum('err' in d for d in D),'to n=8',len(G),'to n=10',sum('m10' in d for d in D),'best:')
        for d in sorted(G,key=F)[:14]: print('  ',d['seed'],int(d['tw']),[round(v,3) for v in d['k0']],[round(v,3) for v in d['k']] if d.get('k') else None,'n6 %.1e n8 %.1e'%(d['m6'],d['m8']),'n10 %.1e'%d['m10'] if 'm10' in d else '-','fine %.1e'%d.get('f10',d['f8']),'psi %.3f form %.3f D %.1e amp %.2f'%(d['psi'],.5*(1-d['k0'][0])*(2-d['k0'][0]),d['D'],d['amp']))
