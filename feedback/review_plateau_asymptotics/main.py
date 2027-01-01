"""Claims (5) and (8): chains, angles to the true leading vectors. usage: main.py NAME [N]; env K (number of steps per half period), POLY"""
import time; from chainlib import *
nm=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else NG[nm]; K=int(os.environ.get('K',48)); t0=time.time(); s=Sol(nm,N,K,poly=int(os.environ.get('POLY',0))).prep(); S=segs(s.b,nm,N,K); print(nm,N,'H %.4f plateau tau %.2f..%.2f length %.3f H, background defect %.3f, segments %.0f s'%(s.H,s.t[0],s.t[-1],s.S[-1]/s.H,s.defect,time.time()-t0),flush=True)
prepare(s); R,L,rate=true(s,S); sn=lambda a,c:np.sqrt(max(0,1-(un(a)@un(c))**2))
from scipy.interpolate import BSpline
def smooth_fn(k,B,m=60):
    """density of a functional by least squares on splines in asinh X"""
    f=s.f[k]; v=np.arcsinh(f['x']/f['rc']); u=v/v[-1]; Q=s.b.C[-1]*f['xs']; t=np.r_[[0]*3,np.linspace(0,1,m-2),[1]*3]; T=np.nan_to_num(BSpline(t,np.eye(m),3)(np.minimum(u,1-1e-13))); w=1/np.sqrt(f['rc']**2+f['x']**2); T=T*w[:,None]; return Q*(T@np.linalg.solve(T.T@((Q/w)[:,None]*T),T.T@(B/w)))
print('leading rate %.4f'%rate); fr=[float(np.interp(s.tn[k],s.t,s.S))/s.S[-1] for k in s.ks]
for k,q in list(zip(s.ks,fr))[::3]:
    G=s.fr[k]; Lt=fn(G,smooth_fn(k,L[k])); Lr=fn(G,L[k]); Rt=G.ax(R[k]); print('  frac %.2f tau %.2f g %.3f | sin(R0,leading direct) %.3f sin(L0,leading adjoint) %.3f (nodal %.3f) | sin(L0,R0) %.3f sin(true L,true R) %.3f sin(R0, true L) %.3f'%(q,s.tn[k],np.interp(s.tn[k],s.t,s.g),sn(s.aR[k],Rt),sn(s.aL[k],Lt),sn(s.aL[k],Lr),sn(s.aL[k],s.aR[k]),sn(Lt,Rt),sn(s.aR[k],Lt)),flush=True)
for lab,U in (('L0',s.aL),('R0',s.aR),('true adjoint',{k:fn(s.fr[k],smooth_fn(k,L[k])) for k in s.ks}),('true direct',{k:s.fr[k].ax(R[k]) for k in s.ks})):
    G,b,th=chain(s,S,U); print('%s axis %s: %d steps, tau %.2f..%.2f: 0.40 -> %.3f (min %.3f) -> %.3f; threshold of the window %.3f | %s'%(nm,lab,len(s.ks)-1,s.tn[s.ks[0]],s.tn[s.ks[-1]],G[-1],G.min(),b,th,' '.join('%.2f'%q for q in G[::4])),flush=True)
print('time %.0f s'%(time.time()-t0))
