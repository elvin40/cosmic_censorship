"""Random cone data with 2, 3, 5 harmonics. One line per datum -> scan.csv. Resumes: finished seeds are skipped."""
import sys,os,warnings; warnings.filterwarnings('ignore'); os.environ['OMP_NUM_THREADS']='1'
from core import *; from multiprocessing import Pool
def data(seed,n=96):
    r=np.random.default_rng(seed); H=[2,3,5][seed%3]; f=[.25,.5,1,2,4][(seed//3)%5]; P=f*P0; t=np.arange(n)*P/n; fam=(seed//15)%4
    j=np.arange(1,H+1) if fam!=1 else 2*np.arange(1,H+1)-1            # fam 1: half-period sign symmetry
    if fam==1 and H==5: j=j[:4]
    u=(r.normal(size=len(j))[:,None]*j[:,None]**(-r.choice([.5,1,2]))*np.cos(2*np.pi*j[:,None]*t/P+r.uniform(0,2*np.pi,len(j))[:,None])).sum(0); u/=np.sqrt((u**2).mean())
    A=r.uniform(.03,.95); 
    if fam==0: m=r.uniform(.6,1.7)*A*A                                  # near ratio 1
    elif fam==1: m=0.
    elif fam==2: m=r.uniform(0,.9)
    else: A=r.uniform(.4,.75); m=r.uniform(.15,.7)                      # near the largest means
    return H,f,fam,-m+A*u,P
def job(seed):
    H,f,fam,ze,P=data(seed)
    try: c=series(ze,P)
    except Bad: return None
    if c['ab']>.93: return None
    o,t,far,mu=rays(c); w=march(c)[0]; th=c['th']; sg=np.sign(th.mean()) or 1
    HT=(sg*th).min()>=1 and (sg*c['B0']).min()>=0
    return [seed,H,f,fam,c['ab'],abs(c['m']),abs(ze).max(),(sg*th).min(),abs(th).max(),abs(th).mean(),(sg*c['B0']).min(),(sg*c['q']).min(),c['a'].max(),int(HT),o,w,mu]
if __name__=='__main__':
    n=int(sys.argv[1]); done={int(l.split(',')[0]) for l in open('scan.csv')} if os.path.exists('scan.csv') else set()
    with Pool(12) as p, open('scan.csv','a') as f:
        for i,r in enumerate(p.imap_unordered(job,[s for s in range(n) if s not in done],8)):
            if r: f.write(','.join(f'{x:.6g}' if isinstance(x,(float,np.floating)) else str(x) for x in r)+'\n')
            if i%200==0: f.flush()
