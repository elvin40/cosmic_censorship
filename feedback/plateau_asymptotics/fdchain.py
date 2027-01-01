"""Independent test of the cone chain with formula axis and weight: flow of ../review_quadratic_chain (finite differences on a moving grid, RK4) and ALL grid functions (no splines).
Chain: first formula cone (constant g0) -> steps H/48 -> cone at the last node with tau<=-2 (or front at X>=TX) -> rest of the half period as one map -> first cone. Each step: largest exit constant by the S-lemma (lib.maxexit).
usage: fdchain.py name N axis(L2|L1|R1) [g0]; env TE: last time; FL floor of the weight"""
import os,sys; sys.dont_write_bytecode=True; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../review_quadratic_chain']; A=sys.argv[:]; sys.argv=[A[0]]
import j3; from j3 import *
nm,N,ax=A[1],int(A[2]),A[3]; g0=float(A[4]) if len(A)>4 else .4; TE=float(os.environ.get('TE',-2)); FL=float(os.environ.get('FL',1e-3)); TF=dict([('6A','6A'),('6B','6')]).get(nm,nm); Z=np.load(CA+'/form_%s.npz'%TF); LW=os.environ.get('LW','L2')
b=load(nm,N); S=segs(b,nm,N); K=len(S); t=b.tf+.75-b.H+np.arange(K+1)*b.H/K; tau=t-b.tf; ks=[k for k in Z['k'] if tau[k]<=TE+.07]; ks=list(range(ks[0],ks[-1]+1)); fr={}; U={}
for k in ks:
    f=b.bg(t[k]/b.H); i=list(Z['k']).index(k); X=f['x']/f['rc']; Q=b.C[-1]*f['xs']; ip=lambda q:np.interp(np.log1p(X),np.log1p(Z['X']),Z[q][i]); c=np.maximum(1-f['x'],0); s=np.arcsinh(X); ds=Q/np.sqrt(f['rc']**2+f['x']**2); w4=X**2*(1+X*X)**-3*c; cs=X**2/(1+X*X)*c; h=np.maximum(X**2/(1+X*X),1e-300)
    g=sm(s,ds,np.r_[0,np.maximum(ip(LW),0)[1:]/h[1:]])/np.maximum(sm(s,ds,np.maximum(ip('R1'),0)),1e-300); g=np.where(X<.1,np.interp(.1,X,g),g)*cs; j=np.argmin(abs(X-1)); F=Fr(b,f,g/g[j]+FL*w4/w4[j]); fr[k]=F
    d=ip(ax); U[k]=F.ax(d) if ax=='R1' else un(F.pr(np.where(F.i,Q*d/np.where(F.i,F.r,1),0)))
y=g0; G=[y]
for k in ks[:-1]: y=maxexit(red(S[k],fr[k],fr[k+1]),U[k],U[k+1],y,fr[k]) if y>1e-4 else 0.; G.append(y)
P=np.eye(N)
for k in list(range(ks[-1],K))+list(range(0,ks[0])): P=S[k]@P
M=red(P,fr[ks[-1]],fr[ks[0]]); z=maxexit(M,U[ks[-1]],U[ks[0]],y,fr[ks[-1]]) if y>1e-4 else 0.
print('%s N %d axis %s weight %s/R1 floor %g: %d steps tau %.2f..%.2f | %.2f -> %.3f at the last node (min %.3f) -> %.3f in the first cone | threshold of the window for the first cone %.2f: %.3f |'%(nm,N,ax,LW,FL,len(ks)-1,tau[ks[0]],tau[ks[-1]],g0,y,min(G),z,g0,thresh(M,U[ks[-1]],U[ks[0]],g0,fr[ks[-1]])),' '.join('%.2f'%q for q in G[::3]),flush=True)
