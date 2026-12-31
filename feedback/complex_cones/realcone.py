"""Task 1 (i). By Theorem 1 of the report the complexified cone is invariant under the real half-period map iff +T or -T preserves the real cone. Cones K={u>=0 on (0,1]} + R V, u=p, N or m (label: any multiple of the shift V allowed).
Test A (necessary, by Perron-Frobenius): the leading mode has one sign modulo V. margin = max over c of min_x (sg*(e-cV)/w)/max|.|, w=1 for p, X^2/(1+X^2) for N, m.
Test B: share of a family of nonnegative bumps u (centers y, relative width s) whose image lies in sigma*K, in -sigma*K, in neither.
usage: realcone.py names (keys of state.GR or aliases)"""
import state; from state import *; from scipy.optimize import linprog
state.GR.update({'../../center_tools/st/s1B':(200,20,14,.05),'../../center_tools/st/s1C':(300,24,14,.04),'s5B':(1000,52,14,.003),'s4C':(700,40,14,.008)}); AL=dict(s1B='../../center_tools/st/s1B',s1C='../../center_tools/st/s1C')
PH=8
class C:
    def __init__(q,nm,shifts=None):
        q.nm=nm; c=q.c=state.get(AL.get(nm,nm)); c.tag=nm; o=q.o=c.s.o; n=c.n; q.x=o.x; q.nx=o.nx; q.I=np.eye(q.nx); q.ii=[int(round(j*n/PH)) for j in range(PH)] if shifts is None else [int(round(c.i0+d/c.H*n))%n for d in shifts]; c.prep(q.ii); q.z=c.w[0]; q.H=c.H
    def ops(q,i):
        """matrices psi -> p, N, m at step i, V, T (sign and size of the leading multiplier removed), rho_c=|u|/r_C"""
        c=q.c; s=c.s; o=q.o; th=s.th[i]; a=s.G[i]/s.B[i]-1; m=c.Rm(i); N=2*th[:,None]*s.Th-a[:,None]*m; return dict(p=o.D,N=N,m=m),c.shift(i),c.Q[i],c.rc[i],th,a      # rc=|u|/r_C (state.py already contains the factor 2)
    def lift(q,M,u):
        """psi with M psi=u (minimum norm, constants removed)"""
        A=np.vstack([M,q.o.A[-1][None]]); return np.linalg.lstsq(A,np.vstack([u,np.zeros((1,u.shape[1]))]),rcond=1e-11)[0]
def onesign(u,v):
    """largest t with u-cv>=t on the points for some c (u scaled so that the best sup norm modulo v is 1)"""
    
    if not (np.isfinite(u).all() and np.isfinite(v).all()): return np.nan
    r=linprog([0,1],A_ub=np.r_[np.c_[-v,-np.ones(len(u))],np.c_[v,-np.ones(len(u))]],b_ub=np.r_[-u,u],bounds=[(None,None),(0,None)],method='highs'); s=r.x[1] if r.status==0 else np.nan
    if not s>0: return np.nan
    r=linprog([0,-1],A_ub=np.c_[v,np.ones(len(u))],b_ub=u/s,bounds=[(None,None),(None,1)],method='highs'); return -r.fun if r.status==0 else np.nan
if __name__=='__main__':
    for nm in sys.argv[1:]:
        q=C(nm); x=q.x[1:]; print('== %s H %.4f nx %d leading multiplier sign %+d, rates'%(nm,q.H,q.nx,int(np.sign(q.z.real))),np.round(np.log(abs(q.c.w[:3]))/q.H,3),flush=True); R={k:[] for k in 'pNm'}; Bm={k:np.zeros(3) for k in 'pNm'}
        for i in q.ii:
            O,V,T,rc,th,a=q.ops(i); w,E=np.linalg.eig(T); e=E[:,abs(w).argmax()].real; X=q.x/rc; W=(X**2/(1+X**2))[1:]
            for k in 'pNm':
                wt=1. if k=='p' else W; f=lambda y:(O[k]@y)[1:]/wt; u,v=f(e),f(V); R[k].append(max(onesign(u,v),onesign(-u,v)))
                if k=='N' and (th[1:-1]*th[2:]<0).any(): continue
                Y=np.geomspace(.3*rc,.97,14); G=np.stack([np.exp(-(np.log(np.maximum(q.x,1e-12)/y)/s)**2) for y in Y for s in (.15,.5,1.5)],1)*(1. if k=='p' else (X**2/(1+X**2))[:,None])
                P=q.lift(O[k],G); err=abs(O[k]@P-G)[1:].max(0); J=T@P
                for j in range(G.shape[1]):
                    if err[j]>1e-2: continue
                    u=f(J[:,j]); t1,t2=onesign(u,v),onesign(-u,v); Bm[k]+=[t1>-1e-6,t2>-1e-6 and not t1>-1e-6,max(t1,t2)<=-1e-6]
        for k in 'pNm': print('  %s: margin of the mode modulo V at %d phases: %s | images of nonnegative bumps: in the cone (after removal of the sign of the leading multiplier) %d, in its negative %d, in neither %d'%(k,PH,np.round(R[k],2),*Bm[k]),flush=True)
