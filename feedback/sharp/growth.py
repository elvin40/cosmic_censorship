"""On the threshold solution of three lines: K(y,V) and kappa(y,V) on the first singular ray V against V-y. Expected for the echoing solution: K ~ .629 log 1/(V-y), kappa ~ (V-y)^{-4.355}, that is log kappa ~ 6.925 K."""
import labels as L;from gap import *
for k,N in ((0,1000),(0,2000),(4,1000),(18,1000)):
    n,(R,f)=lines(k);c=None
    for it in range(4):
        v=np.linspace(0,R,801) if c is None else EL.dn.grid(R,N,c,10.**-(2+it),.7);h=f(v+1e-300);t=EL.thr(v,h,1e-15);z=dn_=EL.dn.run(v,h*t*(1+3e-14));c=v[max(z[1]-1,1)]
    j=int(np.searchsorted(v,c));H=h*t;A,m=L.run(v,H,H,min(j-2,len(v)));K=A[0,:,j];q=A[1,:,j];d=c-v
    print(n,N,'V %.6f'%c)
    i0=[int(np.searchsorted(-d,-x)) for x in 10**np.arange(-.3,-5,-.4)]
    P=[(d[i],K[i],np.log(q[i])) for i in i0 if i<m and np.isfinite(K[i]) and i<j-5]
    for p in P: print('  V-y %.2e K %.3f log kappa %.2f'%p)
    P=np.array(P)[1:];w=P[(P[:,1]>.8)];
    if len(w)>2: print('  slopes: K vs log 1/(V-y) %.3f, log kappa vs K %.2f, log kappa vs log 1/(V-y) %.2f'%(np.polyfit(-np.log(w[:,0]),w[:,1],1)[0],np.polyfit(w[:,1],w[:,2],1)[0],np.polyfit(-np.log(w[:,0]),w[:,2],1)[0]),flush=True)
