import json,time,numpy as np
from solver import Data,margin
from search import unpack
from ratio import phys
for s in (11,4,5):
    u=np.array(json.load(open(f'runs_v1/ratio_{s}.json'))['u'])
    for n in (28,40):
        d=Data(unpack(phys(u),np.exp(u[0]),np.exp(u[1])),n,n)
        for h in (40,96,128):
            t=time.time()
            try: H=d.horizon(0,h); print(s,n,h,H[1],'A %.3f margin %.6f'%(H[0],margin(d,H)[0]),'%.2fs'%(time.time()-t))
            except Exception as e: print(s,n,h,e,'%.2fs'%(time.time()-t))
