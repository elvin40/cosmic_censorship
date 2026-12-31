"""Follow candidate seed 107 of search_alt (long period): harmonics up to 2K-1, L=1.6P. Checkpoint data/longperiod.json"""
from search import *
fn='data/longperiod.json'
if os.path.exists(fn): d=json.load(open(fn)); y=np.array(d[-1]['y']); nc=len(y)-1; Ks=[k for k in (30,40,50) if k>d[-1]['K']]
else:
    r=[json.loads(l) for l in open('data/search_alt.jsonl')]; r=[q for q in r if q['seed']==107][0]; y=np.array(r['y']); nc=20; d=[]; Ks=(16,22,30,40,50)
for K in Ks:
  for rep in range(3):
    n=max(240,10*K); P=np.exp(y[nc]); S=Shoot(K,n,True,L=1.6*P); y=np.r_[y[:nc],np.zeros(S.nc-nc),y[nc:]]; nc=S.nc; f0=np.linalg.norm(S.res(y)); q=S.solve(y,max_nfev=14); y=q.x; R=S.res(y,True); f1=float(np.linalg.norm(S.res(y))); print(K,n,'P %.5f'%np.exp(y[nc]),'res %.1e -> %.1e'%(f0,f1),R[1:] if R else '',flush=True); d.append(dict(K=K,n=n,P=float(np.exp(y[nc])),r=f1,a=float(R[1]) if R else None,y=list(map(float,y)))); json.dump(d,open(fn,'w'))
    if f1>.7*f0: break
