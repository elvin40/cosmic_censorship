"""Background quantities against the top rate r1 on alternating interiors: 36 random ones (rates from echoing/rates.csv) and strong ones 'long f A b' (rates computed here at two steps)."""
from qnorm import *; from quot import quot; import csv; from multiprocessing import Pool
OUT=HERE+'/corr.jsonl'
def job(q):
    nm,r1,d=q
    try:
        b=make(nm,12.,d)
        if not b.ok: return dict(name=nm,d=d,stat='none')
        a=b.amean(); ce=CE(b)[0]; ts=[b.co(b.t0+k*b.H/24) for k in range(24)]; m=max(c['m'].max() for c in ts); z=None
        if r1 is None: w=np.linalg.eigvals(b.map(.8*min(a/(1-a),1),(1.,))[0]); w=w[np.argsort(-abs(w))]; r1=float(np.log(abs(w[0]))/b.H); z=float(np.angle(w[0]))
        l=lamQ(nm,d); return dict(name=nm,d=d,stat='ok',a=a,CE=ce,supmu=m/(1+m),M=float(abs(b.S['h'][0]).max()),r1=r1,arg=z,lamQ=float(l['lamQ']),lamh=float(quot(nm,d,16)['lamh']),mincone=float(min(c['a'] for c in ts)))
    except Exception as e: return dict(name=nm,d=d,stat=repr(e)[:80])
if __name__=='__main__':
    R={int(r['seed']):float(r['rate']) for r in csv.DictReader(open(HERE+'/../echoing/rates.csv')) if r['d']=='0.02'}
    J=[('rough %d'%s,R[s],d) for d in (.05,.035) for s in R]+[('long %g %g %g'%(f,A,x),None,d) for d in (.05,.035) for f in (.5,1,2) for A,x in ((1.6,0),(2,0),(2,.4),(2.4,0),(2.4,-.4),(3,0),(3,.2),(4,0))]
    done={(r['name'],r['d']) for r in map(json.loads,open(OUT))} if os.path.exists(OUT) else set()
    with Pool(4) as p:
        for r in p.imap_unordered(job,[j for j in J if (j[0],j[2]) not in done],1): open(OUT,'a').write(json.dumps(r)+'\n')
