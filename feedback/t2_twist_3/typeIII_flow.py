"""Type III states: flow of d_tau backward and forward at a fixed angle, root followed by continuity. Is there an orbit that stays bounded backward?"""
import numpy as np, typeIII as T
rng=np.random.default_rng(7)
def go(x,sg,root,TM=40.):
    t=0.; last=T.V(x,root)[:4]; k=0; wmax=x[4]**2
    def F(y):
        nonlocal root
        a,b=T.V(y,1)[:4],T.V(y,-1)[:4]; root=1 if np.linalg.norm(a-last)<=np.linalg.norm(b-last) else -1; return sg*T.U(y,root)
    while t<TM and k<4000:
        k1=F(x); h=min(.05,.03*(1+np.abs(x).max())/(1e-9+np.abs(k1).max())); k2=F(x+h/2*k1);k3=F(x+h/2*k2);k4=F(x+h*k3); x=x+h/6*(k1+2*k2+2*k3+k4); t+=h; k+=1; F(x); last=T.V(x,root)[:4]; wmax=max(wmax,x[4]**2)
        if not np.isfinite(x).all() or np.abs(x).max()>200: return 'blow-up',t,x,wmax
    return 'bounded',t,x,wmax
nb=nf=0; n=60
for i in range(n):
    x=np.r_[rng.normal(size=4)*.8,np.sqrt(rng.uniform(.01,2))]; x[0]+=rng.choice([0,1,2]); r=int(rng.choice([1,-1]))
    try: b=go(x,-1,r); f=go(x,1,r)
    except np.linalg.LinAlgError: print('singular'); continue
    nb+=b[0]=='bounded'; nf+=f[0]=='bounded'
    if i<14 or b[0]=='bounded': print(np.round(x,2),r,'| backward',b[0],round(b[1],2),np.round(b[2],3),'| forward',f[0],round(f[1],2),np.round(f[2],3),flush=True)
print('of',n,': bounded backward',nb,', bounded forward',nf)
