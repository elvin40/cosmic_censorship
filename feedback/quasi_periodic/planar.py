"""(1) Test for a Poincare-Bendixson structure of Mallet-Paret-Smith/Sell and Fiedler-Mallet-Paret type: there a fixed planar projection is injective on limit sets, so distinct periodic orbits have disjoint simple closed images.
Counts crossings between the curves of the stored solutions in planes of two scalars of the state, and self-crossings.  (2) Lyapunov dimension from the rates in data/spec_*.json."""
import sys,json,glob,os; sys.dont_write_bytecode=True; import tori as t, numpy as np
N=1500; NM=['s1B','s2B','s3B','s4C','s5B','d21B','d31B','d41B','d51B','d32B']; C={}
for nm in NM:
    f=nm if nm[:2]!='s1' else '../../center_tools/st/'+nm; s,h,H=t.solver.load(t.F+'/cone_long_period/st/'+f); z=np.load(t.F+'/cone_long_period/st/'+f+'.npz'); sg=float(z['sg']); k=np.arange(N)/N; v=s.at(h,k); f=s.o.rhs(v); th,G,B=s.o.fields(v); hx=v@s.o.D.T; a=G[:,-1]/B[:,-1]-1; F=f@s.o.A[-1]
    b=2*B[:,0]*np.exp(-k*H); from_=np.r_[0,np.cumsum((b+np.r_[b[1:],2*B[0,0]*np.exp(-H)])/2*H/N)]; I=from_[:-1]; tot=from_[-1]/(1-np.exp(-H)); L=(tot-I)*np.exp(k*H)              # u*-u in units of r_C
    p=f[:,0]*L/(2*B[:,0]); q=np.gradient(np.r_[p[-3:]*sg,p,p[:3]*sg],1/N)[3:-3]*L/(2*B[:,0]*H)                                                                                 # d phi_c/dT, d^2 phi_c/dT^2, T=-log(u*-u)
    amax=(G/B-1).max(1); T=dict(theta_C=th[:,-1],zeta=-F,a_C=a,dphi_c=p,ddphi_c=q,max_a=amax,log_L=np.log(L)); odd={'theta_C','zeta','dphi_c','ddphi_c'}
    C[nm]={k_:(np.r_[w,-w] if k_ in odd else np.r_[w,w]) if sg<0 else w for k_,w in T.items()}; C[nm]['sg']=sg
def segs(P): return P[::3],np.roll(P[::3],-1,0)
def cross(P,Q,same=False):
    a,b=segs(P); c,d=segs(Q); o=lambda p,q,r:(q[...,0]-p[...,0])*(r[...,1]-p[...,1])-(q[...,1]-p[...,1])*(r[...,0]-p[...,0]); a,b,c,d=a[:,None],b[:,None],c[None],d[None]; X=(o(a,b,c)*o(a,b,d)<0)&(o(c,d,a)*o(c,d,b)<0)
    if same: n=len(X); i,j=np.indices(X.shape); X&=(abs(i-j)>2)&(abs(i-j)<n-2); return X.sum()//2
    return X.sum()
for A,B_ in (('theta_C','zeta'),('theta_C','a_C'),('zeta','a_C'),('dphi_c','ddphi_c'),('dphi_c','log_L'),('theta_C','max_a')):
    P={}
    for nm in NM:
        w=np.stack([C[nm][A],C[nm][B_]],1); P[nm]=w
        if C[nm]['sg']>0: m=np.array([-1 if k_ in ('theta_C','zeta','dphi_c','ddphi_c') else 1 for k_ in (A,B_)]); P['-'+nm]=w*m
    K=list(P); print('plane (%s,%s): self-crossings'%(A,B_),{k:int(cross(P[k],P[k],True)) for k in K if k[0]!='-'}); Z=[[int(cross(P[a],P[b])) for b in K[:i]] for i,a in enumerate(K)]; tot=[(K[i],K[j]) for i in range(len(K)) for j in range(i) if Z[i][j]==0]
    n=sum(len(r) for r in Z); print('   pairs of different orbits that cross: %d of %d; zero-drift pairs:'%(n-len(tot),n),{(a+','+b):Z[K.index(a)][K.index(b)] for a in ('s2B','s3B','s4C','s5B') for b in ('s1B','s2B','s3B','s4C') if K.index(b)<K.index(a)},flush=True)
print()
for f in sorted(glob.glob(t.D+'/data/spec_*.json')):
    r=json.load(open(f)); w=sorted(r['rates'],reverse=True); w.remove(min(w,key=lambda v:abs(v-(1-r['kappa'])))); w=[0. if abs(v)<(.015 if r['name'][:2]!='s4' else .06) else v for v in w]; w.remove(0.)                                          # (4 is noisy near 0)
    if r['name'][:2] in('s5',): w=[v for v in w if v>.4]; print(r['name'],'growing physical rates above 0.4:',len(w)); continue                                           # drop the shift and the constant of phi
    def ky(w): c=np.cumsum(w); j=np.where(c<-1e-12)[0]; return (j[0]+c[j[0]-1]/abs(w[j[0]])) if len(j) and j[0]>0 else (0 if len(j) else np.nan)
    print('%-5s growing physical %d | Lyapunov dimension: all physical rates %.2f, without the leading rate %.2f, without all growing rates %.2f'%(r['name'],sum(v>.015 for v in w),ky(w),ky(w[1:]),ky([v for v in w if v<=.015])))
