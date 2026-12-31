"""uniform random points of the box m<200, n<480; keeps those with one-step bound > theta (far.py at single points): pilot list and an unbiased estimate of the length of the full list"""
from far import *
import random; random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
N=Norm(1.005,1.15,[1,3,.3,1.1]); r=load('data/ref3.npz',64,100,N); F=Far(r,64,100); P=int(sys.argv[1]); keep=[]; est=[0]*4; box=[]
for j in range(4):
    pts=[(int(2*random.randrange(100)+SM[j]),random.randrange(240)*2+1 if j==0 else random.randrange(480)) for _ in range(P)]; c=0
    for m,n in pts:
        ph=(1.,) if m==0 or m>=64 else (1.,1j); v=max(F.cols(j,1-2*(n%2),m>=64,n>=F.Nn,*np.array([[m,m,n,n]],float).T,ph=q)[0] for q in ph)
        if v>.95: keep.append((j,m,n,float(v))); c+=1
    size=100*(240 if j==0 else 480); est[j]=2*size*c/P; print('field',j+1,'fraction',c/P,'columns about %.0f +- %.0f'%(est[j],2*size*(c/P*(1-c/P)/P)**.5),'max m,n of hits',max((q[1] for q in keep if q[0]==j),default=0),max((q[2] for q in keep if q[0]==j),default=0),flush=True)
random.shuffle(keep); print('total',sum(est)); json.dump(dict(list=keep),open(sys.argv[3] if len(sys.argv)>3 else 'pilot.json','w'))
