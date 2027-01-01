"""Own version of (J3): steps H/48 from tau=.75-H to -2, then the passage as one map. Axis b = exact adjoint solution from <h_x,.> at the exit, weight = regularized |b/(v-cV_x)| (rule of the report, weight II), cone constant carried by the exact trust-region value minA.
background: a stored solution, or a changed one (not a solution): AMP (factor on h), KER=eta,seed (memory kernel times 1+eta*random smooth function), WARP=e (h(t+e sin(2 pi t/H)),x)).   QUOT=0: no quotient. usage: j3.py NAME N [g0]"""
from lib import *
AMP=float(os.environ.get('AMP',1)); KER=os.environ.get('KER'); WARP=float(os.environ.get('WARP',0)); QUOT=os.environ.get('QUOT','1')=='1'; TAG='%g_%s_%g'%(AMP,KER,WARP); MOD=TAG!='1_None_0'
class Mod(Flow):
    """not a solution of the field equation; rho_c recomputed from the changed h"""
    def __init__(b,*a):
        super().__init__(*a)
        if AMP!=1 or WARP:
            n=1024; o=b.s0.o; X=o.x; B0=[]
            for i in range(n): B0.append(o.fields(np.atleast_2d(b.hat(i/n,np.minimum(X,1.))))[2][0,0])
            B0=np.array(B0); t=np.arange(n)*b.H/n; w=B0*np.exp(-t)*b.H/n; w0=np.append(w,w[0]*np.exp(-b.H)); I=np.r_[0,np.cumsum((w0[1:]+w0[:-1])/2)]; rc=(I[-1]/(1-np.exp(-b.H))-I[:-1])*np.exp(t); b.rc,b.B0,b.n=rc,B0,n
    def hat(b,sig,x): return AMP*super().hat(sig+WARP*np.sin(2*np.pi*sig)/b.H,x)
    def K(b,f):
        K=super().K(f)
        if KER:
            e,s=KER.split(','); r=np.random.default_rng(int(s)); c=r.normal(size=(4,4)); X=f['x']/f['rc']; u=np.log1p(X)/np.log1p(1/f['rc']); P=np.array([np.cos(np.pi*k*u) for k in range(4)]); K=K*(1+float(e)*np.einsum('ij,im,jn->mn',c,P,P)/4)
        return K
def load(nm,N):
    b=(Mod if MOD else Flow)(nm,N); fn=CA+'/arr_%s%s.npy'%(nm,TAG if MOD else '')
    if not os.path.exists(fn): np.save(fn,arrival((Mod if MOD else Flow)(nm,300)))
    b.tf=float(np.load(fn)); return b
def segs(b,nm,N,K=48):
    fn=CA+'/seg_%s_%d_%s.npy'%(nm,N,TAG)
    if not os.path.exists(fn): t=b.tf+.75-b.H+np.arange(K+1)*b.H/K; np.save(fn,np.array([b.seg(t[k]/b.H,t[k+1]/b.H)[0] for k in range(K)]))
    return np.load(fn)
def sm(s,ds,g,w=.15): k=np.exp(-.5*((s[:,None]-s[None])/w)**2)*ds[None]; return np.sqrt(k@(g*g)/k.sum(1))
def w2(f,Q,B,v,quot=True,fl=1e-3):
    X=f['x']/f['rc']; c=np.maximum(1-f['x'],0); s=np.arcsinh(X); ds=Q/np.sqrt(f['rc']**2+f['x']**2); w4=X**2*(1+X*X)**-3*c; z=v
    if quot: q=Q*w4; z=v-(q@(v*f['Vx']))/(q@f['Vx']**2)*f['Vx']
    cs=X**2/(1+X*X)*c; h=np.maximum(X**2/(1+X*X)*np.maximum(c,.03),1e-300); g=sm(s,ds,np.r_[0,(B/Q)[1:-1]/h[1:-1],0])/np.maximum(sm(s,ds,z),1e-300); g=np.where(X<.1,np.interp(.1,X,g),np.where(f['x']>.97,np.interp(.97,f['x'],g),g))*cs; i=np.argmin(abs(X-1)); return g/g[i]+fl*w4/w4[i]
def chain(F,Q,S,B,v,ke,quot,g0=.4,wt_=None,fl=1e-3):
    K=len(S); fr=[]; rk=[]
    for k in list(range(ke+1))+[K]:
        w=w2(F[k],Q[k],B[k],v[k],quot,fl) if k<K else w2(F[0],Q[0],B[0],v[0],quot,fl); r=np.sqrt(np.maximum(Q[k]*w,0)); e=un(r*F[k]['Vx']) if quot else 0*r; fr.append((r,e))
    Ms=list(S[:ke]); P=np.eye(len(S[0]))
    for s in S[ke:]: P=s@P
    G=[g0]; bn=lambda k,i:(lambda q:q-fr[i][1]*(fr[i][1]@q))(np.where(fr[i][0]>1e-13*fr[i][0].max(),B[k]/np.maximum(fr[i][0],1e-300),0)); b0=bn(0,0); A=1/(g0*b0@b0); cs=0; co=[]
    for i,M in enumerate(Ms):
        (r,e),(r1,e1)=fr[i],fr[i+1]; k1=i+1 if i<ke else K; j=r>1e-13*r.max(); X=r1[:,None]*M/np.where(j,r,np.inf)[None]; X=X-np.outer(e1,e1@X); X=X-np.outer(X@e,e); c=bn(i,i); u=un(c); ker=X-np.outer(X@u,u); vv=r*v[i]; vv=vv-e*(e@vv); g=np.linalg.norm(X@vv)/np.linalg.norm(vv)
        if i<ke: cs+=np.log(np.linalg.norm(ker,2)/g); co.append((u@un(vv))**2)
        A=minA(X.T@X,c,A); sc=(B[k1]@(M@v[i]))/(B[i]@v[i]); c1=bn(k1,i+1); A=A/sc**2; G.append(1/(A*(c1@c1)))
    (r,e),(r1,e1)=fr[ke],fr[0]; j=r>1e-13*r.max(); X=r1[:,None]*P/np.where(j,r,np.inf)[None]; X=X-np.outer(e1,e1@X); X=X-np.outer(X@e,e); F_=Id(len(r),e); F_.i=j; G.append(maxexit(X,un(bn(ke,ke)),un(b0),G[-1],F_) if G[-1]>1e-5 else 0.)
    return np.array(G),cs,np.array(co)
if __name__=='__main__':
    nm,N=sys.argv[1],int(sys.argv[2]); b=load(nm,N); S=segs(b,nm,N); K=len(S); t=b.tf+.75-b.H+np.arange(K+1)*b.H/K; F=[b.bg(x/b.H) for x in t]; Q=[b.C[-1]*f['xs'] for f in F]; [f.__setitem__('f0',Fr(b,f,W(f,2)).r) for f in F]; fx=F[K]; Fx=Fr(b,fx,W(fx,2),QUOT); B=[None]*(K+1); B[K]=Fx.r*Fx.ax(fx['hx'])
    for k in range(K-1,-1,-1): B[k]=S[k].T@B[k+1]; B[k]/=np.linalg.norm(B[k])
    v=[F[0]['hx']]
    for k in range(K): v.append(S[k]@v[-1]); v[-1]/=abs(v[-1]).max()
    T=np.eye(N)
    for s in S: T=s@T
    e=np.linalg.eigvals(T); e=e[np.argsort(-abs(e))][:3]; ev=np.log(abs(e))/b.H; d=max(1-abs(un(F[k+1]['f0']*(S[k]@F[k]['Vx']))@un(F[k+1]['f0']*F[k+1]['Vx'])) for k in range(K)); ke=int(np.argmin(abs(t-b.tf+2)))
    G,cs,co=chain(F,Q,S,B,v,ke,QUOT,float(sys.argv[3]) if len(sys.argv)>3 else .4)
    print('%s N %d change %s quotient %s H %.3f | rates %s%s, largest 1-cos of V_x over a step %.1e | 0.40 -> %.3f at tau_e -> %.3f after the passage | smallest on the way %.3f | cos2(b,v) min %.3f, at tau_e %.3f | log contraction %.2f'%(nm,N,TAG if MOD else 'none',QUOT,b.H,np.round(ev,3),'' if abs(e[0].imag)<1e-8*abs(e[0]) else ' COMPLEX',d,G[-2],G[-1],G.min(),co.min(),co[-1],cs),flush=True)
