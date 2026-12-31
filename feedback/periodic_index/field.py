"""Field computations. usage: field.py NAME M NE K EPS NEPS [lams]
A identity P_eps = 2int(B-x)tau^2 + Var_{2xdx}(psibar) - eps Var_G(Gamma);  B spectrum of the regeneration operator K(lam)=(d_t+lam-L0)^{-1}Bk on loops psi(t+H)=sg psi(t);
C branch of the time translation E_tr in the frame of central time (generator L_eps+eps <Gamma>_G chi);  D background numbers. Results: field_*.json, one key per finished part (resume: a part that is present is skipped)."""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../amplitude_branch')
from common import *; from scipy.sparse.linalg import LinearOperator,eigs
a=sys.argv; nm=a[1]; m,ne,k=map(int,a[2:5]); nE=int(a[6]); lams=[float(x) for x in a[7:]] or [1.]
D=os.path.dirname(os.path.abspath(__file__)); fn=D+'/field_%s_%d_%d_%d.json'%(nm,m,ne,k); R=json.load(open(fn)) if os.path.exists(fn) else {}
def put(key,v): R[key]=v; json.dump(R,open(fn,'w'),indent=0); print(key,str({a:([round(float(x),4) for x in np.ravel(b)][:14]) for a,b in v.items()}) if isinstance(v,dict) else 'stored',flush=True)
s=BG(nm,m,ne,k,float(a[5])); H=s.H; n=s.nx; o=s.o; one=np.ones(n); print(a[1:],'nx',n,'H %.4f kappa %.4f'%(H,s.kap),rss(),flush=True)
if 'A' not in R:
    J=(s.w*s.xq)@s.VT; y=s.w@s.V; pol=np.array([s.x**p for p in range(1,8)]).T; d=[]
    for i in range(0,m,m//4):
        F=s.F(i); P=F-np.outer(y-J,y-J); W=2*s.w*s.xq; C=s.VA-W@s.VA; P2=2*s.VT.T@((s.w*(s.V@(s.B[i]-s.x)))[:,None]*s.VT)+C.T@(W[:,None]*C)+s.b(i); q=lambda M:abs(pol.T@M@pol).max(); d.append([q(P-P2),q(P)])
    put('A',dict(defect=max(x[0] for x in d),size=min(x[1] for x in d)))
if 'D' not in R:
    ii=range(m); v=np.array([s.hs[i]@(-s.b(i))@s.hs[i] for i in ii]); y=s.hs[:m]@s.mean; q=np.array([s.Q(i)@s.hs[i] for i in ii])
    put('D',dict(kappa=s.kap,H=H,mean_var=v.mean(),mean_phi2=((y-y.mean()*(s.sg>0))**2).mean(),ratio=v.mean()/((y-y.mean()*(s.sg>0))**2).mean(),var_range=[v.min(),v.max()],qh_range=[q.min(),q.max()],min_B_minus_x=float((s.B-s.x).min())))
E0=None
for lam in lams:
  for sg in (1,-1):
    key='B lam %g sg %d'%(lam,sg)
    if key in R: continue
    if E0 is None: E0=s.maps(0.)[0]
    dt=H/m; f=np.exp(-lam*dt); M=np.eye(n)
    for e in E0: M=f*(e@M)
    A=np.linalg.inv(sg*np.eye(n)-M)
    def mv(u):
        g=u.reshape(m,n); g=np.einsum('ijk,ik->ij',s.Bk[:m],g); gn=np.concatenate([g[1:],sg*g[:1]]); 
        def run(p,keep):
            out=[p]
            for i in range(m): p=f*(E0[i]@(p+dt/2*g[i]))+dt/2*gn[i]; out.append(p)
            return out
        r=run(np.zeros(n),0)[-1]; return np.array(run(A@r,1)[:m]).ravel()
    w=eigs(LinearOperator((m*n,m*n),matvec=mv,dtype=float),k=10,ncv=50,tol=1e-6,return_eigenvectors=False); w=w[np.argsort(-abs(w))]
    put(key,dict(eig=[[z.real,z.imag] for z in w],eps_real=[1/z.real for z in w if abs(z.imag)<1e-6*abs(z)]))
if 'C' not in R and nE:
    W=[ (lambda q:q/q.sum())(s.w*(s.V@g)) for g in s.G]; mr=np.array([(W[i]@s.V)@s.Gam(i) for i in range(m+1)]); chi=s.f+s.x*np.einsum('jk,ik->ij',o.D,s.hs)
    s.maps(0.); sv=(s.g1,); X=chi[:,:,None]*mr[:,None,:]; gX=s.gauss(X); lab=s.g1; cen=[lab[j]+gX[j] for j in (0,1)]; out=[]
    lo=lambda w:(np.log(abs(w))/H)
    for e in np.linspace(0,1,nE+1):
        r=[e]
        for G1 in (lab,cen):
            s.g1=G1; w=np.linalg.eigvals(s.maps(e)[1]); w=w[np.argsort(-abs(w))][:9]; r.append([[float(lo(z)),float(np.angle(z)/np.pi)] for z in w])
        out.append(r); print('eps %.3f label %s | central %s'%(e,*[' '.join('%+.4f(%.2f)'%tuple(z) for z in q[:7]) for q in r[1:]]),flush=True)
    put('C',out)
print(rss())
