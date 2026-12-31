"""random search in the families of toy.py (g constant or g(t)=g0+g1 cos(2t+p)): sign conditions (b<=0 for all t; F_0>0 for all t) and leading rate at eps=1"""
import numpy as np, toy, collections
from scipy.linalg import expm
rng=np.random.default_rng(1); J=toy.J; N=160; dt=np.pi/N; out=[]
def LL(h,y,g,t,e,both=False):
    def F0(t):
        H=np.array([h(t),h(t,1)]).T; w=h(t,1)-h(t); r=J.T@w-y*(y@w); G=np.array([[h(t)@r,h(t,1)@r],[h(t,1)@r,g(t)]]); Hi=np.linalg.inv(H); return Hi.T@G@Hi
    d=1e-4; dF=(F0(t+d)-F0(t-d))/(2*d); l=dF@h(t); bb=l@h(t,1); f=F0(t); return np.eye(2)+np.linalg.solve(J.T-np.outer(y,y),f+e*np.outer(l,l)/bb),bb,np.linalg.eigvalsh(f)[0]
best=[]
for tr in range(4000):
    a1=rng.choice([-1,1])*np.exp(rng.normal(0,.5)); a3=rng.normal(0,.1); b3=rng.normal(0,.1); Y=np.exp(rng.normal(.3,.7)); th=rng.uniform(0,np.pi); g0=np.exp(rng.normal(1.5,1.5)); g1=rng.uniform(-.8,.8)*g0; p=rng.uniform(0,6.28)
    c=lambda k,t,d:k**d*np.cos(k*t+d*np.pi/2); s=lambda k,t,d:k**d*np.sin(k*t+d*np.pi/2)
    h=lambda t,d=0:np.array([c(1,t,d)+a3*c(3,t,d),a1*s(1,t,d)+b3*s(3,t,d)]); y=Y*np.array([np.cos(th),np.sin(th)]); g=lambda t:g0+g1*np.cos(2*t+p)
    T=(np.arange(24)+.5)*np.pi/24
    if min(abs(np.linalg.det(np.array([h(t),h(t,1)]))) for t in T)<.05: continue
    q=[LL(h,y,g,t,1.) for t in T]; 
    if max(x[1] for x in q)>=-1e-3: continue
    pos=min(x[2] for x in q)>0; tr1=np.mean([np.trace(x[0]) for x in q])
    T2=(np.arange(200)+.5)*np.pi/200; out.append((np.mean([np.trace(LL(h,y,g,t,1.)[0]) for t in T2]),pos,0,np.sign(a1),a1,a3,b3,Y,th,g0,g1,p))   # other multiplier: rate = mean trace, since h' has multiplier -1
out=np.array(out,float); print('admissible',len(out)); 
for pos in (0,1):
    for sg in (-1,1):
        o=out[(out[:,1]==pos)&(out[:,3]==sg)]; print('F0>0' if pos else 'F0 not >0','orientation',sg,'n',len(o),'no growth at eps=1:',(o[:,0]<0).sum(),'min second rate',np.round(o[:,0].min(),3) if len(o) else None)
        if (o[:,0]<0).any(): print('   example',np.round(o[o[:,0].argmin()],4).tolist())
np.save('toy2.npy',out)
