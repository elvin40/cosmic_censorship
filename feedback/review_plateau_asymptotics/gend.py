"""Task 5: g on the core curve near the end, at fixed positions of the next front, and the limit curve. Also the constant-hyperbola prediction g=(Z/H)^2/(3(U/H)^2)."""
from chainlib import *
for nm in ('3','4','5C','6A','7b'):
    b=load(nm,NG[nm]); t=b.tf+.75-b.H+np.linspace(0,1,1600)*b.H; rows=[]
    for x in t:
        f=b.bg(x/b.H); tau=x-b.tf; z=outer0(f)/f['rc']; X=f['x']/f['rc']
        if not (-.8*b.H<tau<.2): continue
        i=np.where((X>1.9)&(X<max(.75*z if z>1.2 else 1e9,2.4)))[0]; d=abs(f['th'][i]**2-1)+abs(f['a'][i]-1); j=i[d.argmin()]; lam=f['B'][j]/f['x'][j]; rows.append((tau,z,1-(f['B'][0]/f['rc'])/lam,lam,d.min()))
    r=np.array(rows); i0=int(np.argmin(abs(r[:,0]+1.5))); o=[]
    for Z in (100,30,10,5,3.2):
        k=[i for i in range(1,len(r)) if r[i,1]<Z<=r[i-1,1] and r[i,0]>-4]; o.append('X=%g: %.3f (defect %.2f, tau %.2f)'%(Z,r[k[0],2],r[k[0],4],r[k[0],0]) if k else 'X=%g: -'%Z)
    lo=r[(r[:,1]>3.2)&(r[:,2]<.15)]; s=r[r[:,1]>3.2]; print(nm,'H %.2f g at the front position '%b.H+', '.join(o)+' | share of the time with g<0.150: %.3f'%(len(lo)/len(s)),flush=True)
c=2.08
for u in (2.6,2.8,3.,3.1,3.2,3.3,3.45,3.6): print('hyperbola U/H %.2f g %.3f'%(u,c*c/3/u**2))
