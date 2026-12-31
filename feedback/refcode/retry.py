"""Unresolved runs of outcomes.jsonl repeated on finer grids: uniform 2N, 4N, then 1601 rays clustered at the center (core R/200). retry.jsonl"""
from outcomes import *
def run1(a):
    n,N,s=a
    if n[:3]=='adv':
        g=np.random.default_rng(int(n[3:])).normal(size=8);g/=np.linalg.norm(g);R=6.3;f=lambda v:sum(x*A*EL.G(v+1e-300,c,.35) for x,A,c in zip(g,AI,CSs))
    elif n[:3]=='two': R=6.5;f=two(float(n[3:]))
    else: R,g=SL.L[n];f=lambda v:g(np.maximum(v,1e-12))
    o=[]
    for lab,gr,M in (('u2',lambda m:lin(R,m),2*N-1),('c',lambda m:clus(R,m,1e-4*R,R/200,.6),1201),('u4',lambda m:lin(R,m),4*N-3)):
        k=classify(f,s,gr,M)[0];o.append((lab,k))
        if k!=UNR: break
    return dict(z=[n,N,s],o=o)
if __name__=='__main__':
    import outcomes as Q
    Q.SL=SL=load('scanlines',H+'/../scan/lines.py');AD=load('scanadv',H+'/../scan/adv.py');Q.AI=AI=AD.AI;v,vp=lin(2.9,801);Q.TI=thr(v,vp,EL.G(v+1e-300,1,.3),1e-13);v,vp=lin(6.5,1601);Q.TO=thr(v,vp,EL.G(v+1e-300,5,.4),1e-13)
    P=H+'/retry.jsonl';done={tuple(json.loads(l)['z']) for l in open(P)} if os.path.exists(P) else set();J=[]
    for l in open(H+'/outcomes.jsonl'):
        r=json.loads(l)
        if 'unres' in r: J+=[(r['z'][0],r['z'][1],r['thr']*(1+x)) for x in r['unres']]
    J=[j for j in J if j not in done];print(len(J),'runs')
    with get_context('fork').Pool(int(sys.argv[1])) as p,open(P,'a') as fh:
        for r in p.imap_unordered(run1,J): fh.write(json.dumps(r)+'\n');fh.flush()
