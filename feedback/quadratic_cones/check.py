"""Checks: K against the full Jacobian; E=V_x as a solution; the plateau value of the kernel (sigma=theta there, not 0)."""
from forms import *
for nm in sys.argv[1:]:
    b=Bg(nm); o=b.o; r=[]; pl=[]
    for i in range(0,b.n,max(1,b.n//10)):
        s=i/b.n; f=b.f(s); J=o.rhs(f['h'][None],True)[1][0]; b1=f['be'][-1]; Jp=o.D@(J@o.I+np.outer(f['V'],b1)); L=b.Lp(f)
        r.append(max(abs((Jp@p-L@p)).max()/abs(f['K']@p).max() for p in (np.cos(3*b.x),b.x*np.exp(-b.x),np.ones(b.N))))
        z=(abs(f['a']-1)<.02)&(abs(abs(f['th'])-1)<.02)
        if z.sum()>4: j=np.where(z)[0][z.sum()//2]; pl.append((f['th'][j],b.x[j]*f['hx'][j],f['a'][j]))
    print(nm,'nodes',b.N,'K against Jacobian: max %.1e median %.1e'%(max(r),np.median(r)),'| plateau samples (theta, sigma, a):',np.round(pl[:4],3).tolist(),flush=True)
