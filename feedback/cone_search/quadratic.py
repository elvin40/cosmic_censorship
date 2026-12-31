"""Quadratic cones {f: f'Qf>=0, l(f)>=0}: invariance <=> exists t>=0 with P'QP-tQ>=0. Data: dh polynomial of degree<n modulo translation; images are NOT projected.
1 self-similar control; 2 natural energy on threshold; 3 explicit forms beta V(x1)^2-int a f^2; 4 SDP over local forms int(-a w^2+b Vh^2), and full Q."""
from energy import *; from twosided import quot; from amp import ell; import cvxpy as cp, scipy.linalg as sl
sys.path.insert(0,H0+'/../smooth_case')
def basis(o,n,G,ker):                            # G-orthonormal basis of polys<n modulo ker (translation)
    Bs=np.polynomial.chebyshev.chebvander(2*o.x-1,n-1); U,s,Vt=np.linalg.svd(np.linalg.cholesky(G).T@Bs,full_matrices=False); return Bs@Vt.T/s
def css():
    from css576 import guess,newton
    for k2 in (1/3,.57613,.69688):
        for M in (40,48):
            o=Ops(M); h,_,_=newton(o,guess(k2,o)); k,a,Kg=lin(o,h,np.eye(M),(1,1,1)); H=HE; Pc=sl.expm(Kg/(-a)*H)
            E,p,wq,F2=Eform(o,h); Bs=np.polynomial.chebyshev.chebvander(2*o.x-1,15); _,s,Vt=np.linalg.svd(p@Bs,full_matrices=False); Z=Bs@Vt[:-1].T/s[:-1]
            e=np.sort(np.linalg.eigvals(Z.T@E@Z).real); X=Pc@Z; L=-(X.T@E@X)+np.exp(2*H)*(Z.T@E@Z); lam=np.linalg.eigvalsh((L+L.T)/2)
            print('css k2=%.5f M=%d'%(k2,M),'E lowest',np.round(e[:4],3),'negative',(e<0).sum(),'| min eig of e^{2H}E - P\'EP (>=0 expected): %.2e, max %.1e'%(lam[0],lam[-1]),flush=True)
def lmi(Q,PZ,Z,N,ts):                            # best t: min eigenvalue of P'QP-tQ relative to t*|Q|
    b=(-np.inf,0); q0=Z.T@Q@Z; q1=PZ.T@Q@PZ
    for t in ts: b=max(b,(np.linalg.eigvalsh(q1-t*q0)[0]/(t*abs(np.linalg.eigvalsh(q0)).max()),t))
    return b
def thr(tag,T,M=64,n=20):
    B,S=bgrun(tag,128,Tend=7.5); K=kit(B,S,T,M); o,h=K['o'],K['h']; Qp,P=quot(K); x=o.x; y,wq=np.polynomial.legendre.leggauss(100); y=(y+1)/2; wq=wq/2; Ev=o.ev(np.eye(M),y)
    mass=lambda f:(Ev.T*(wq*f(y)))@Ev; G=mass(lambda y:1+0*y)
    Bs=np.polynomial.chebyshev.chebvander(2*x-1,n-1); C=Qp@Bs; U,s,Vt=np.linalg.svd(np.linalg.cholesky(G+1e-14*np.eye(M)).T@C,full_matrices=False); Z=C@Vt[:-1].T/s[:-1]; PZ=P@Z   # gauge-fixed, orthonormal in L2
    ts=np.geomspace(1.,9000.,60); print(tag[4:],'T %.2f M %d n %d'%(K['T'],M,n),'smallest/largest singular value of basis %.1e'%(s[-2]/s[0]))
    E,_,_,_=Eform(o,h); print('  natural energy, best min eig/(t|Q|):',np.round(lmi(-(E+E.T)/2,PZ,Z,None,ts),4),'at t=e^{2H}:',np.round(lmi(-(E+E.T)/2,PZ,Z,None,[np.exp(2*HE)]),4))
    x0=Qp@h; x0=x0/abs(x0).max(); out=[]
    for x1 in (.35,.4,.45,.5,.6,.8,1.):
        l=ell(K,o,x1,x0)
        for nm,a in (('1',lambda y:1+0*y),('x',lambda y:y),('x^2',lambda y:y**2),('1+x^2/.25',lambda y:1+4*y*y),('(1+x^2/.49)^2',lambda y:(1+y*y/.49)**2)):
            A=mass(a); A0=A/(x0@A@x0)
            for th in np.geomspace(.02,3,25):   # Q=l^2 - A0/(1+th): th=allowed excess; contains x0 iff th>0
                Q=np.outer(l,l)-A0/(1+th); b=lmi(Q,PZ,Z,None,ts); out.append((b[0]*1.,round(b[1],1),x1,nm,round(th,2)))
    out.sort(reverse=True); print('  Q=V(x1)^2-|f|_a^2/((1+c)|x0|_a^2): best (rel margin, t, x1, a, c):',[(round(float(q[0]),5),)+q[1:] for q in out[:3]],'number feasible',sum(q[0]>0 for q in out),'of',len(out)); 
    if out[0][0]>0:
        _,_,x1,nm,th=out[0]
        l=ell(K,o,x1,x0); a=dict([('1',lambda y:1+0*y),('x',lambda y:y),('x^2',lambda y:y**2),('1+x^2/.25',lambda y:1+4*y*y),('(1+x^2/.49)^2',lambda y:(1+y*y/.49)**2)])[nm]; A=mass(a); Q=np.outer(l,l)-A/(x0@A@x0)/(1+th); e=np.linalg.eigvalsh(Z.T@Q@Z); print('   inertia (+,-):',(e>0).sum(),(e<0).sum(),'range of feasible t:',[round(float(t),0) for t in ts if np.linalg.eigvalsh(PZ.T@Q@PZ-t*Z.T@Q@Z)[0]>0][::200] if 0 else [f(t for t in ts if np.linalg.eigvalsh(PZ.T@Q@PZ-t*Z.T@Q@Z)[0]>0) for f in (min,max)])
    # SDP: local forms
    W=K['W']; Vh=np.zeros((len(y),M)); Vh=(Ev@(o.A@np.diag(x**2)@W))/y[:,None]**2; Wm=Ev@W; Fm=Ev@Qp      # Vh=gV/x^3
    sc=abs(Wm@Z).max(); Wm,Vh=Wm/sc,Vh/sc; ks=8; ch=np.polynomial.chebyshev.chebvander(2*y-1,ks-1); hats=[np.exp(-((y-c)/.12)**2) for c in np.linspace(0,1,9)]
    grid=lambda q,X:[ (X@Z).T@((wq*hh)[:,None]*(X@Z)) for hh in hats]; grid1=lambda X:[(X@PZ).T@((wq*hh)[:,None]*(X@PZ)) for hh in hats]
    I=np.eye(Z.shape[1])
    for nm,terms in (('-a w^2 + b Vh^2, a>=0, b free',((Wm,-1),(Vh,0))),('-a dh^2 + b Vh^2, a>=0, b free',((Fm,-1),(Vh,0)))):
        res=[]
        for t in (10.,50.,200.,600.):
            q=[(cp.Variable(9,nonneg=True) if s_==-1 else cp.Variable(9)) for _,s_ in terms]; m=cp.Variable()
            Q0=sum((-1 if s_==-1 else 1)*sum(v[i]*g for i,g in enumerate(grid(0,X))) for v,(X,s_) in zip(q,terms)); Q1=sum((-1 if s_==-1 else 1)*sum(v[i]*g for i,g in enumerate(grid1(X))) for v,(X,s_) in zip(q,terms))
            D=Q1/t-Q0; pr=cp.Problem(cp.Maximize(m),[(D+D.T)/2>>m*I]+[cp.norm(v,'inf')<=1 for v in q]); 
            try: pr.solve(solver=cp.CLARABEL); ev=np.linalg.eigvalsh(Q0.value); res.append((t,float('%.2e'%m.value),int((ev>1e-9).sum()),int((ev<-1e-9).sum()),[np.round(v.value,3).tolist() for v in q]))
            except Exception as ex: res.append((t,str(ex)[:200]))
        bst=max((r for r in res if len(r)>2),key=lambda r:r[1],default=(0,0,0,0,res)); print('  SDP',nm,'(t, margin, inertia +,-):',[r[:4] for r in res]); print('     coefficients at best t:',bst[4],flush=True)
if __name__=='__main__':
    if "css" in sys.argv: css()
    for tag,T in ((TAGS[0],4.86),(TAGS[1],4.36),(TAGS[0],5.0),(TAGS[0],4.6),(TAGS[0],4.3)): thr(tag,T)
    thr(TAGS[0],4.86,64,30); thr(TAGS[0],4.86,48,20)
