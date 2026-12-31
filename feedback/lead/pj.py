import json,sys
for d in sorted(map(json.loads,open(sys.argv[1])),key=lambda d:d['c']):
    print('c %.5e N %d db %.1e b %.12e gap %.6f'%(d['c'],d['N'],d['db'],d['lo']['b'],d['gap'])); [print('   u*%.7f v%.4f'%(q['us'],q['v']),q['s'][:230]) for q in (d['lo'],d['hi'])]
