"""zoom at the end point in the restart family. args: c0 c1 nc bw nsplit file"""
from jumpC import *
if __name__=='__main__':
    a=sys.argv; N=1500; th=sched(rgrid(N),-5.96e-5,1e-4); K=[d for f in ('j3.jsonl','j4.jsonl') for d in map(json.loads,open(f)) if 0<=d['c']<=8.6e-5 and d['db']<1e-9]; k=np.polyfit([d['c']-7e-5 for d in K],[d['lo']['b'] for d in K],3); bw=float(a[4]); fb=lambda c:np.polyval(k,c-7e-5)
    with get_context('fork').Pool(8) as P,open(a[6],'a') as fh:
        for r in P.imap_unordered(JG,[(float(c),fb(c)-bw,fb(c)+bw,N,int(a[5]),th) for c in np.linspace(float(a[1]),float(a[2]),int(a[3]))]): fh.write(json.dumps(r)+'\n');fh.flush()
