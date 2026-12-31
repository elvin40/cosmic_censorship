"""trapped null geodesics: iterate the half-period map on a grid; survivors shrink like exp(-Lam H k) at a hyperbolic orbit. Then Newton from the best returns. args: n"""
from geo import *
n=int(sys.argv[1]); g=Geo(n); la=np.linspace(np.log(.02),np.log(800),260); a,b=np.meshgrid(np.linspace(.01,.995,240),la); a,b=a.ravel(),b.ravel(); x,q=a.copy(),np.exp(b); idx=np.arange(a.size); cell=(.985/240)*(la[1]-la[0])*np.exp(b)
print('sol',n,'H %.4f'%g.H,flush=True); S0=a.size; best=None
for k in range(1,6):
    x,q=g.map(x,q,n=int(50*g.H)); ok=np.isfinite(x); idx=idx[ok]; x,q=x[ok],q[ok]; A=cell[idx].sum(); print('  after %d half periods: %d survivors, area %.4e'%(k,ok.sum(),A),flush=True)
    if k==1: r=np.hypot(x-a[idx],np.log(q)-b[idx]); o=np.argsort(r)[:400]; ca,cb,cr=a[idx][o],b[idx][o],r[o]
    if len(idx)==0: break
    last=idx.copy()
print('  region of last survivors: x %.3f..%.3f  q %.3f..%.3f'%(a[last].min(),a[last].max(),np.exp(b[last]).min(),np.exp(b[last]).max()),' smallest return distance %.3g'%cr[0],flush=True)
found=[]; seeds=[]
for i in range(len(ca)):
    if all(np.hypot(ca[i]-s[0],cb[i]-s[1])>.15 for s in seeds): seeds.append((ca[i],cb[i]))
Z=np.array(seeds[:25])
for it in range(25):                                      # vectorized Newton over seeds
    e=1e-6; P0=np.concatenate([Z,Z+[e,0],Z+[0,e]]); X,Q=g.map(P0[:,0],np.exp(P0[:,1]),n=int(100*g.H)); F=np.c_[X,np.log(Q)].reshape(3,len(Z),2)
    ok=np.isfinite(F).all((0,2)); Z=Z[ok]; F=F[:,ok]
    if not len(Z): break
    J=np.stack([(F[1]-F[0])/e,(F[2]-F[0])/e],2); d=np.linalg.solve(J-np.eye(2),(Z-F[0])[...,None])[...,0]; nd=np.linalg.norm(d,axis=1); Z=Z+d*np.minimum(1,.2/np.maximum(nd,1e-300))[:,None]
    if (nd<1e-9).all(): break
if len(Z):
    for z,jj,dd in zip(Z,J,nd):
        if dd<1e-7 and all(np.linalg.norm(z-y)>1e-5 for y in found):
            found.append(z); m=np.linalg.eigvals(jj); L=np.log(abs(m).max())/g.H; _,_,K=g.map(z[:1],np.exp(z[1:]),n=600,keep=True); xs=[c[1][0] for c in K]
            print('  PERIODIC: x0 %.5f q0 %.5f multipliers %s det %.5f Lam %.4f x range %.3f..%.3f  l->inf rates 1-Lam/2 = %.4f, next %.4f'%(z[0],np.exp(z[1]),np.round(m,4),np.linalg.det(jj),L,np.nanmin(xs),np.nanmax(xs),1-L/2,1-1.5*L),flush=True)
print('  periodic orbits found:',len(found))
