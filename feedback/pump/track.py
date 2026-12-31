"""Second script: (1) eps-homotopy with fine steps, all leading multipliers matched step to step, along the real path and along two complex detours eps=t+-i*eta*4t(1-t);
(2) pump strength in the FULL operator: L_del=<L>+del*(L-<L>); (3) first-order slope. Self-similar names K<value>.  usage track.py NAME STEPS NEPS [ne k]"""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','2'); sys.dont_write_bytecode=True
import numpy as np, resource, json; from scipy.linalg import expm; from scipy.optimize import linear_sum_assignment as lsa
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../no_mode',D+'/../return_map',D+'/../ladder']; import lib
nm,m,ne=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); el=tuple(map(int,sys.argv[4:6])); tag='track_'+'_'.join(sys.argv[1:])
if nm[0]=='K' and nm!='K13':
    import family as fm; K=float(nm[1:]); J,k=el or (12,8); s=fm.E(np.r_[1.,.75,2.**-np.arange(1,J+1),0.],k); H=1.7227; h,aC=fm.state(K,s); m=8; ts=np.linspace(0,H,m+1); kk=np.sqrt(K); r,L=s.rhs(h[None],True)
    hs=h[None]+kk*ts[:,None]; L=np.repeat(L,m+1,0); sg=1.; kap=aC; print('residual %.1e'%abs(r[0]-kk)[:-1].max()); d=dict(D=np.einsum('ijk,ik->ij',L,hs)-r[0])
else: d=lib.load(nm,m,el); s,H,ts,hs,sg,L,kap=d['s'],d['H'],d['ts'],d['hs'],d['sg'],d['L'],d['kap']
nx=s.nx; x=s.x; I=np.eye(nx); dt=H/m; xi=np.r_[0,1/x[1:]]; DR=s.D if hasattr(s,'D') else s.o.D; DL=getattr(s,'DL',DR); Th=I-s.A; _,G,B=s.fields(hs)
L0=np.array([np.where((v>=0)[:,None],v[:,None]*DR,v[:,None]*DL)+c[:,None]*Th for v,c in zip(B-x,(G-B)*xi)]); g=np.sqrt(3)/6
def gauss(A):
    P=np.concatenate([A[-3:-1],A,A[1:3]]); return [sum(np.prod([(c-b)/(a-b) for b in range(-2,4) if b!=a])*P[a+2:a+2+m] for a in range(-2,4)) for c in (.5-g,.5+g)]
A0,A1=gauss(L0),gauss(L-L0)
def mul(f,left=False):
    M=np.eye(nx)*1.; E=[]
    for i in range(m):
        a,b=f(i); e=expm(dt/2*(a+b)+np.sqrt(3)/12*dt*dt*(b@a-a@b)); E.append(e); M=e@M
    Q=(M-M[0])[1:,1:]
    if not left: w=np.linalg.eigvals(Q); return w[np.argsort(-abs(w))]
    w,R=np.linalg.eig(Q); return w,R,np.linalg.inv(R),E
fmt=lambda w:' '.join('%+.4f(%s)'%(np.log(abs(z))/H,('-' if z.real<0 else '+') if abs(z.imag)<1e-7*abs(z) else '%.2fpi'%(np.angle(z)/np.pi)) for z in w)
hom=lambda e:mul(lambda i:(A0[0][i]+e*A1[0][i],A0[1][i]+e*A1[1][i]))
w0=hom(0.); w1=hom(1.); nk=8; print(nm,el,'nx',nx,'m',m,'H %.5f kappa %.4f 1-kappa %.4f'%(H,kap,1-kap)); print(' eps=0:',fmt(w0[:nk])); print(' eps=1:',fmt(w1[:nk]),flush=True)
j=int(np.argmin(abs(w0-sg))); _,_,_,E=mul(lambda i:(A0[0][i],A0[1][i]),True); M=np.eye(nx)
for e in E: M=e@M
Q=(M-M[0])[1:,1:]; sv=np.linalg.svd(Q-w0[j].real*np.eye(nx-1)); u=sv[0][:,-1]; l=np.zeros((m+1,nx)); l[m,1:]=u; l[m,0]=-u.sum()      # left null vector from the SVD (inverse of the eigenvector matrix is inaccurate)
e_=1e-3; fd=[(lambda v:np.log(abs(v[np.argmin(abs(v-sg))]))/H)(hom(q)) for q in (-e_,e_)]; print(' phi multiplier: d rate/d eps by difference quotient %.4f; two smallest singular values of S0-(%+.0f): %.1e %.1e'%((fd[1]-fd[0])/2/e_,sg,sv[1][-1],sv[1][-2]))
for i in range(m-1,-1,-1): l[i]=l[i+1]@E[i]
Al=(l*hs).sum(1); Bl=(l*d['D']).sum(1); print(' phi multiplier no. %d at eps=0, %.7f; slope %.4f, range of l0(D)/l0(h) over a period [%.2f,%.2f], variation of l0(h) %.1e'%(j+1,w0[j].real,np.trapezoid(Bl,ts)/np.trapezoid(Al,ts),(Bl/Al).min(),(Bl/Al).max(),np.ptp(Al)/abs(Al.mean())),flush=True)
def path(eta):
    W=w0[:nk+6].copy().astype(complex); mx=0
    for t in np.linspace(0,1,ne+1)[1:]:
        v=hom(t+1j*eta*4*t*(1-t)) if eta else hom(t); v=v[:nk+12]; C=abs(np.log(v[None]/W[:,None]).real)+abs(np.angle(v[None]/W[:,None])); r,c=lsa(C); mx=max(mx,C[r,c][:nk].max()/H); W=v[c]
    return W,mx
for eta in (0.,.15,-.15):
    W,mx=path(eta); print(' path eta %+.2f (largest matched jump %.3f in the log per unit time):'%(eta,mx),'  '.join('%s -> %s'%(fmt([a]),fmt([b])) for a,b in zip(w0[:6],W[:6])),'| phi ->',fmt([W[j]]),flush=True)
Lm=np.trapezoid(L,ts,axis=0)/H; F=gauss(L); Z=np.linalg.eigvals((Lm-Lm[0])[1:,1:]); Z=Z[np.argsort(-Z.real)]; print(' generator of the time-averaged FULL operator:',np.round(Z[:6],4),'pi/H %.4f'%(np.pi/H))
for q in (0.,.25,.5,.75,1.): print('  full operator, oscillating part x %.2f:'%q,fmt(mul(lambda i:(Lm+q*(F[0][i]-Lm),Lm+q*(F[1][i]-Lm)))[:6]),flush=True)
print('rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20)
