"""Flagged pairs again at 2x and 4x: concavity gap on all rays except the last 3 cells' width of the coarse grid (v<=1-3/300)."""
from mid import *
import mid
def f(a):
    r=job(a);return a,r.get('f'),[(o[0],round(o[2],5),round(o[4],5),o[5],round(o[6],2)) for o in r.get('o',[]) if o[0] in('near 0.999','near 0.9999')]
if __name__=='__main__':
    with get_context('fork').Pool(3) as p:
        for r in p.imap(f,[(s,N) for s in json.load(open('flag.json'))[:int(sys.argv[1])] for N in (300,600,1200)]): print(*r,flush=True)
