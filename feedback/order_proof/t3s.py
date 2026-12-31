import json,sys
for f in sys.argv[1:]:
    D=[json.loads(l) for l in open(f)];G=[d for d in D if 'all' in d];print(f,len(D),'ok',len(G),'codes',sum('code' in d for d in D),'err',[d for d in D if 'err' in d][:2])
    for key in ('all','arr'):
        G.sort(key=lambda d:d[key][0]);print(key)
        for d in G[:12]: print('  %.5f y %.3f v %.3f K %.3g eig %.4g'%tuple(d[key]),d['z'],'Kmax %.2f'%d['Kmax'])
    print('min eig',min((d['mineig'],str(d['z'])) for d in G))
