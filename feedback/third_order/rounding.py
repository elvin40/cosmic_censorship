"""Is the largest error of the |C3| formula rounding? correlate with small pair denominators."""
from cubic import *
rng=np.random.default_rng(1);o=[]
for _ in range(1500):
    hs=rng.permutation([1,1,-1] if rng.random()<.5 else [1,-1,-1])
    th=rng.uniform(.2,2.8,3);f=rng.uniform(0,6.28,3);sg=rng.choice([1,-1],3);rho=10**rng.uniform(-1,1,3)
    rho[2]=-(sg[0]*rho[0]*(1-np.cos(th[0]))+sg[1]*rho[1]*(1-np.cos(th[1])))/(sg[2]*(1-np.cos(th[2])))
    if not .1<rho[2]<10: continue
    ps,es=zip(*[wv(rho[i],th[i],f[i],sg[i],hs[i]) for i in range(3)]);al,k,H,inv,R=solve(ps,[np.outer(e,e) for e in es]);c=rate(al,k,H,inv)
    d,z,hel,ph=tree(ps,es);i=[j for j in range(3) if hel[j]!=np.sign(sum(hel))][0]
    a,b,g=abs(z[0]-z[1]),abs(z[1]-z[2]),abs(z[0]-z[2]);ar=abs(((z[0]-z[2]).conj()*(z[1]-z[2])).imag)/2
    val=2*abs(k[-1][0])*d[i]**4/abs(np.prod(d))/abs((d*z).sum())/(a*b*g/4/ar)
    big=max(abs(H).max(),1)**2*max(1/min(abs(d)),1)**2
    o.append([abs(abs(c)/val-1),abs(abs(c)-val)/big,val/big])
o=np.array(o);print("n",len(o),"rel err median %.1e max %.1e; error divided by size of intermediate terms: max %.1e"%(np.median(o[:,0]),o[:,0].max(),o[:,1].max()))
