from core import *; from volt import kap
b=make('path 1',10.,.05)
for be in (0.,.5): S=setup(b,be); print(be,np.round(kap(S,np.exp(2.263*b.H),4),3), np.log(np.sort(abs(np.linalg.eigvals(S['P0'])))[::-1][:4])/b.H,flush=True)
for Dl,Xs in ((.4,8.),(.2,8.),(.2,9.6),(.1,8.)):
    v=V(b,0.,Dl,Xs); 
    for c in (2.263,):
        k=np.linalg.eigvals(v.square(v.mat(c))); k=k[np.argsort(-abs(k))][:5]; print(Dl,Xs,np.round(k,3),flush=True)
v=V(b,0.,.2,9.6); F,MU=v.trial(2.263,'h'); 
for j in (0,20): 
    q=v.g[j]@MU[j]; print('M u outside spline range:',np.linalg.norm(q-v.Q[j]@(v.Q[j].T@q))/np.linalg.norm(q)); f=F[j]-2.263*b.wt(v.t[j]); print('F-c h (should be 0)',np.abs(f)[:150].max(),np.abs(b.wt(v.t[j])).max())
