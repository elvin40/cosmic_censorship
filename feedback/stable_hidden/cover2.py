from iv import *; import json
for a0,a1,da,want,dP in ((.0654,.0657,.0001,-1,.0005),(.0714,.0726,.0001,1,.0005),(.068,.0695,.0005,1,.001)):   # last: control, must fail
    r=cover(a0,a1,da,want,dP,h=1/1024,depth=4 if a0!=.068 else 2); print(a0,a1,'type',want,'failures',r[0],'boxes',r[1],flush=True)
    open('cover.jsonl','a').write(json.dumps(dict(a0=a0,a1=a1,type=want,failures=int(r[0]),boxes=int(r[1])))+'\n')
