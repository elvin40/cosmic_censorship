"""Items 2, 3: outcome scans on the referee's own grid of s. Codes: ev = author's scan/ev.py (outcome 0/1/9), dn = referee's dn.py. Results scan2.csv (skip-if-done): job, code, N, list of s, outcomes.
Outcome strings: 0 dispersal, 1 mu>=threshold, 9 nonfinite value (dn: overshoot of mu through 1 in one step at strong collapse)."""
import sys,os,csv,numpy as np
from multiprocessing import get_context
sys.path.insert(0,'../scan');sys.path.insert(0,'../redshift')
HERE=os.getcwd();os.chdir('../scan');import ev,lines,adv,json;os.chdir(HERE);import dn
C=json.load(open('../scan/changes.json'));X0=np.exp(np.linspace(np.log(.07),np.log(4),101)+.011)
P=lambda R,l:(R,lambda r:sum(a*ev.G(r,c,w) for a,c,w in l))
L={'L1':(lines.L['L1'],C['L1']['changes'][0][1]),'L5':(lines.L['L5'],C['L5']['changes'][0][1]),'L14':(lines.L['L14'],C['L14']['changes'][0][1]),'L4':(lines.L['L4'],C['L4']['changes'][0][1])}
# own two-pulse lines for the fine scan: close pair of opposite sign, outer pulse stronger; inner pulse with shell of the same sign at the edge
L['F1']=(P(4.6,[(.23,1,.3),(-.12,2.6,.3)]),None);L['F2']=(P(6.5,[(.25,1,.3),(.075,4.5,.4)]),None)
def thr(f,r):
    A=.05
    while ev.run(r,A*f)[0]!=1:A*=1.07
    return ev.bis(lambda A:ev.run(r,A*f)[0],A/1.07,A,1e-6)[0]
def job(z):
    k,code,N,kind=z
    if k[0]=='R': a=np.random.default_rng(int(k[1:])).normal(size=8);a/=np.linalg.norm(a);a=a*np.array(adv.AI);R=6.3;f=lambda r:sum(x*ev.G(r,c,.35) for x,c in zip(a,adv.CS));s0=None
    else: (R,f),s0=L[k]
    if s0 is None: r=ev.grid(R,1200);s0=thr(f(r),r)
    x=X0 if kind=='own' else np.exp(np.arange(np.log(.1),np.log(3.),.005)+.0017)
    if kind=='own': d=10**np.linspace(-3.7,-.6,25);x=np.sort(np.r_[X0,1-d,1+d])
    r=ev.grid(R,N) if code=='ev' else np.linspace(0,R,N+1);h=f(r) if code=='ev' else np.r_[f(np.array([1e-9]))[0],f(r[1:])]
    o=''.join(str((ev.run(r,s0*y*h) if code=='ev' else dn.run(r,s0*y*h))[0]) for y in x)
    t=[(i,o[i:i+2]) for i in range(len(o)-1) if o[i]!=o[i+1]]
    return [k,code,N,kind,'%.6f'%s0,len(x),o.count('0'),o.count('1'),o.count('9'),' '.join('%s@%.5f'%(b,x[i+1]) for i,b in t)]
if __name__=='__main__':
    F='scan2.csv';done={tuple(q[:4]) for q in csv.reader(open(F))} if os.path.exists(F) else set()
    J=[(k,c,N,'own') for k in ('L1','L5','L14') for c in ('ev','dn') for N in (1300,2600)]+[('R%d'%i,c,N,'own') for i in range(20) for c,N in (('ev',800),('dn',800),('dn',1600))]+[(k,c,1200,'fine') for k in ('L4','L14','L5','F1','F2') for c in ('dn','ev')]
    J=[z for z in J if tuple(map(str,z)) not in done]
    with get_context('fork').Pool(6) as p,open(F,'a',newline='') as fh:
        for q in p.imap_unordered(job,J): csv.writer(fh).writerow(q);fh.flush();print(q,flush=True)
