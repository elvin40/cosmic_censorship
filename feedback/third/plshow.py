import json,sys,numpy as np
for f in sys.argv[1:]:
    D={tuple(q):(a,b) for q,a,b in map(json.loads,open(f))}; X=sorted({q[0] for q in D}); Y=sorted({q[1] for q in D}); print(f,len(D),'smallest singular value x 1e4, full system; columns Im z =',Y)
    for x in X: print(x,[('%5.0f'%(1e4*D[x,y][0]) if (x,y) in D else '  .  ') for y in Y],'| square',[('%7.1e'%D[x,y][1] if (x,y) in D else '.') for y in Y])
