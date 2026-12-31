# sign of the sixth-order coefficient W6 of 1-lambda at arrival, by polynomial fit in t=s^2 of evolved runs
import sys,time,numpy as np
sys.path.insert(0,'review_scan')
from dn import run,grid
N=int(sys.argv[1]) if len(sys.argv)>1 else 801
v=grid(1.,N);rng=np.random.default_rng(1)
def W(h):
    o=run(v,h);assert o[0]==0,'run did not complete'
    return 1-np.exp(-o[2][-1])
def coeffs(h):
    h=h/np.sqrt(W(1e-3*h)/1e-6)          # normalize W2=1
    t=np.linspace(.004,.06,11);y=np.array([W(np.sqrt(ti)*h)/ti for ti in t])
    return np.polyfit(t,y,4)[::-1][:4],np.polyfit(t,y,5)[::-1][:4]   # W2,W4,W6,W8 at two fit degrees
def basis(kind,m,x):
    if kind=='fourier': return np.array([np.cos(np.pi*k*x) for k in range(1,m+1)]+[np.sin(np.pi*k*x) for k in range(1,m+1)])
    if kind=='bumps': c=np.linspace(.05,.95,m);return np.array([np.exp(-((x-ci)/(.7/m))**2) for ci in c])
    if kind=='poly': return np.array([x**k for k in range(1,m+1)])
    if kind=='steps': c=np.linspace(.05,.95,m);return np.array([np.tanh(60*(x-ci)) for ci in c])
t0=time.time()
for kind,m in (('fourier',3),('bumps',5),('poly',5),('steps',5)):
    B=basis(kind,m,v);res=[]
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 12):
        a,b=coeffs(rng.standard_normal(len(B))@B);res.append((a[1],a[2],b[2],a[3]))
    r=np.array(res)
    print(kind,'W4 min %.3f | W6 (deg4 fit) min %.3f max %.3f | W6 (deg5 fit) min %.3f | W8 min %.3f | %.0fs'%(r[:,0].min(),r[:,1].min(),r[:,1].max(),r[:,2].min(),r[:,3].min(),time.time()-t0),flush=True)
