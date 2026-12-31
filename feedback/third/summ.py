import json,sys
for f in sys.argv[1:]:
    L=[json.loads(l) for l in open(f)]; ok=[r for r in L if 'c' in r]; k1=[r for r in ok if abs(r['P']-3.4455)<.01 and r['c']<1e-4]; k2=[r for r in ok if abs(r['P']-7.696)<.02 and r['c']<1e-4]
    from collections import Counter; print(f,len(L),Counter(r['st'] for r in L),'sol1',len(k1),'sol2',len(k2)); R=[r for r in ok if r not in k1 and r not in k2]
    for r in sorted(R,key=lambda r:r['c'])[:25]: print('  sd %d %s P0 %.2f P %.4f a %.5f res %.1e c %.1e it %d'%(r['sd'],r['st'],r['P0'],r['P'],r['a'],r['r'],r['c'],r['it']))
