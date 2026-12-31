"""extrema of phi_c on one u axis (stage-2 units); refit of u*"""
import numpy as np; from scipy.interpolate import CubicSpline; from scipy.optimize import minimize_scalar
z=np.load('chain.npz')
def ext(H,umax=np.inf):
    u,c=H[:,0],H[:,1]; out=[]; last=None
    i=np.arange(3,len(u)-3); k=i[((c[i]>=c[i-1])&(c[i]>c[i+1]))|((c[i]<=c[i-1])&(c[i]<c[i+1]))]
    for j in k:
        w=slice(max(0,j-12),j+13); 
        if np.ptp(u[w])<=0 or u[j]>umax: continue
        p=np.polyfit((u[w]-u[j])/np.ptp(u[w]),c[w],4); t=np.linspace(-.5,.5,2001); y=np.polyval(p,t); s=1 if c[j]>c[j-3] else -1; m=np.argmax(s*y)
        if out and abs(out[-1][1]-y[m])<.5: continue
        out.append((u[j]+t[m]*np.ptp(u[w]),y[m]))
    return out
to2=lambda e,u0,rC:[(u0+rC*a,b) for a,b in e]
e1=ext(z['H1']); e2=ext(z['H2'])
print('stage1',e1); print('stage2',e2)
# stage 1 u -> stage 2 units
E1=[((a-z['u01'])/z['rC1'],b) for a,b in e1]
for k in ('1500_lo','1500_hi','3000_lo','3000_hi'):
    e3=to2(ext(z['H3_'+k]),z['u02'],z['rC2']); 
    A=[x for x in E1 if x[1]<-3.5 or x[1]>4][:2]+[x for x in e2 if abs(x[1])>3.5][:1]+[x for x in e3 if abs(x[1])>3.6][:3]
    U=np.array([a[0] for a in A]); print('\nstage 3',k,'extrema',[round(float(a[1]),3) for a in A])
    # u* from 4 extrema #2..#5 : best equal spacing ; and from three
    f=lambda us,s:-np.log(us-U[s])
    us0=U[4]
    for nm,s in (('ext 2-5',slice(1,5)),('ext 1-5',slice(0,5)),('ext 3-5',slice(2,5)),('ext 2-6',slice(1,6)),('ext 3-6',slice(2,6))):
        g=lambda l:np.std(np.diff(f(U[s][-1]+np.exp(l),s))); l=np.linspace(np.log(1e-9),np.log(1e-3),4000); v=[g(x) for x in l]; j=int(np.argmin(v)); us=U[s][-1]+np.exp(l[j]); print(nm,'best u*-u_last %.3e'%np.exp(l[j]),'spacings',np.round(np.diff(f(us,s)),3),'std %.3f'%v[j])
    for us in (z['us2'],): pass
    H=z['H3_'+k]; ue=z['u02']+z['rC2']*H[-1,0]; print('run ends u',ue,'u6',U[-1]); 
    for d in (0,1e-3,3e-3,1e-2,3e-2,.1): us=ue+d*(ue-U[4]); print(' u*=u_end%+.0e*(u_end-u5): spacings'%d,np.round(np.diff(-np.log(us-U)),3))
