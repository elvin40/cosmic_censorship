"""Long runs from the best stored profiles of slowpulse.py: random restarts by perturbation (basin hopping), finer knots. Second code: allorder/onecone.py is run by slowpulse3.py."""
import sys,json,time,numpy as np
from scipy.optimize import minimize
from slowpulse import make
eps,G,Amin,lo,hi,per,seed=[float(x) for x in sys.argv[1:8]]
D=[json.loads(l) for l in open('slowpulse.jsonl')];D=[d for d in D if d['kind'] in('opt','hop')];D.sort(key=lambda d:d['refined']);rng=np.random.default_rng(int(seed))
vg,ev,kn=make(lo,hi,eps,G,Amin,per=int(per));ev2=make(lo,hi,eps,G,Amin,per=int(per),n=600)[1];k=np.array(kn)
def go(y,it=600):
    r=minimize(lambda z:[np.nan_to_num(np.asarray(a,float),nan=1e3) for a in vg(z)],y/np.abs(y).max(),jac=True,method='L-BFGS-B',options=dict(maxiter=it,maxfun=it+200));return float(r.fun),r.x
t0=time.time();C=[]
for d in D[:6]: C.append(go(np.interp(k,np.linspace(d['lo'],d['hi'],len(d['y'])),d['y'])))
C.sort(key=lambda z:z[0]);f,y=C[0];hist=[f]
while time.time()-t0<140:
    z=y.copy();m=rng.integers(3)
    if m==0: z=z+rng.uniform(.05,.5)*np.abs(y).max()*np.exp(-((k-rng.uniform(lo,hi))/rng.uniform(.1,1))**2)*rng.choice([-1,1])
    elif m==1: z=np.interp(k+rng.uniform(-.6,.6),k,z)
    else: c=rng.uniform(lo,hi);z=np.where(k<c,z*np.exp(rng.normal()*.5),z)
    F,Y=go(z,400)
    if F<f-1e-6: f,y=F,Y;hist.append(f)
a=ev2(y);z=dict(kind='hop',eps=eps,Gset=G,Amin=Amin,lo=lo,hi=hi,per=per,hist=hist[-4:],refined=float(a[0]),A=float(a[2]),y=[float('%.7g'%i) for i in y])
open('slowpulse.jsonl','a').write(json.dumps(z)+'\n');print({q:v for q,v in z.items() if q!='y'},'%.0fs'%(time.time()-t0))
