from iv import *; from fsys import P0star; from scipy.optimize import brentq
import json
print('float: P0*=1 at',brentq(lambda a:P0star(a)-1,.06,.08),' P0*=1+al at',brentq(lambda a:P0star(a)-1-a,.06,.08),flush=True)
for a0,a1,da,want,dP in ((0.,.03,.002,-1,.01),(.03,.0655,.001,-1,.005),(.0725,.09,.0005,1,.0025),(.09,.16,.002,1,.01)):
    r=cover(a0,a1,da,want,dP,h=1/512); print(a0,a1,'type',want,'failures',r[0],'boxes',r[1],flush=True)
    open('cover.jsonl','a').write(json.dumps(dict(a0=a0,a1=a1,type=want,failures=int(r[0]),boxes=int(r[1])))+'\n')
