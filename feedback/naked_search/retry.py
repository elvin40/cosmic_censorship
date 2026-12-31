"""retry.py N: repeat, with N rays, the shapes of the 801 runs that contain an 'open' zoom (gain >= 1 and no threshold law on both sides)."""
import json,glob,sys,time;from search import *
N=int(sys.argv[1]);T=time.time();only=sys.argv[2:]
for f in sorted(glob.glob(D_+'/*_801.jsonl')):
    nm=os.path.basename(f)[:-10]
    if only and nm not in only: continue
    fn=f'{D_}/{nm}_{N}.jsonl';done={json.loads(l)['k'] for l in open(fn)} if os.path.exists(fn) else set()
    for o in map(json.loads,open(f)):
        if o['k'] in done: continue
        if 'line' in o and not any(p['D']>0 and p['D']-p['base']>=1 and not (p['law'][0] and p['law'][1] and min(p['law'][0][0],p['law'][1][0])>.3 and p['D']-p['base']>=5) for p in o['peaks']): continue
        if time.time()-T>1080: sys.exit('time')
        try: r=job(nm,o['k'],N)
        except Exception as e: r=dict(k=o['k'],N=N,err=repr(e)[:200])
        open(fn,'a').write(json.dumps(r)+'\n')
