"""Newton iteration for invariant sets with two frequencies, and for periodic orbits of several laps, in the frame of the past cone (t=-log r_C, x=r/r_C in [0,1]).
torus: X(theta,t), Phi_P(X(theta,0))=X(theta+rho,0) modulo constants of h.  Unknowns X at M angles and K sections (multiple shooting), P, rho.
laps : M different laps of one periodic orbit, Phi_{P_j}(X_j)=X_{j+1}.  Unknowns X_j, P_j.
Flow: Radau collocation with q stages, Newton iteration in every time element, exact derivative of the discrete flow.
usage: tori.py torus A:B rho amp  |  tori.py laps A:B[:C..]   (states of cone_long_period/st and center_tools/st). Saves data/<tag>.npz after every step and resumes."""
import os,sys; sys.dont_write_bytecode=True; os.environ.setdefault('OMP_NUM_THREADS','4'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','4')
D=os.path.dirname(os.path.abspath(__file__)); F=D+'/..'; sys.path[:0]=[F+'/cone_long_period',F+'/ladder']; import numpy as np, solver, full, time, json
NE,KX,EPS,Q,NT,K=(int(v) if '.' not in v else float(v) for v in os.environ.get('GRID','10,12,.05,4,48,6').split(','))
o=full.S(9,NE,KX,EPS,X1=1.); nx=o.nx; c_,a_=solver.radau(Q); R0=np.eye(nx); R0[:,0]-=1                        # R0 h = h-h(0)
c0=np.r_[0,c_]; EX=solver.lag(c0,1+c_)                                                                           # extrapolation of the stage polynomial to the next element
def flow(X,T,n,tan=True):
    """X (M,nx), T (M,) duration, n elements. returns end state, derivative (M,nx,nx), d/dT (M,nx)"""
    M=len(X); S=np.tile(np.eye(nx),(M,1,1)); dT=np.zeros((M,nx)); st=None; x=X.copy(); I=np.eye(Q*nx); one=np.tile(np.eye(nx),(Q,1))
    for e in range(n):
        dt=T/n; Y=np.repeat(x[:,None],Q,1) if st is None else np.einsum('ij,mjk->mik',EX,st)+0*x[:,None]
        for it in range(12):
            f,J=o.rhs(Y.reshape(-1,nx),True); f=f.reshape(M,Q,nx); J=J.reshape(M,Q,nx,nx); r=Y-x[:,None]-dt[:,None,None]*np.einsum('ij,mjk->mik',a_,f)
            A=I-dt[:,None,None]*np.einsum('ij,mjkl->mikjl',a_,J).reshape(M,Q*nx,Q*nx); d=np.linalg.solve(A,-r.reshape(M,-1,1))[...,0]; m=abs(d).max()
            if not np.isfinite(m) or m>50: raise FloatingPointError
            Y=Y+(d*min(1,.5/m)).reshape(M,Q,nx)
            if m<1e-9: break
        if m>1e-4: raise FloatingPointError
        if tan: 
            af=np.einsum('ij,mjk->mik',a_,f).reshape(M,-1)/n; Z=np.linalg.solve(A,np.concatenate([np.tile(one,(M,1,1)),af[:,:,None]],2)); G=Z[:,-nx:,:nx]; dT=np.einsum('mij,mj->mi',G,dT)+Z[:,-nx:,nx]; S=G@S
        st=np.concatenate([x[:,None],Y],1); x=Y[:,-1].copy()
    return x,S,dT
def rot(M,rho):
    """trigonometric interpolation: (R X)_j = X(theta_j+rho); and dR/drho.  M odd"""
    k=np.arange(-(M//2),M//2+1); th=np.arange(M)/M; E=np.exp(2j*np.pi*np.outer(th,k)); R=E*np.exp(2j*np.pi*k*rho)@E.conj().T/M; dR=E*(2j*np.pi*k*np.exp(2j*np.pi*k*rho))@E.conj().T/M; return R.real,dR.real
def load(nm):
    f=nm if nm[:2]!='s1' else '../../center_tools/st/'+nm; s,h,H=solver.load(F+'/cone_long_period/st/'+f); z=np.load(F+'/cone_long_period/st/'+f+'.npz'); sg=float(z['sg']); Ev=s.o.ev(np.minimum(o.x,1.)); P=2*H if sg<0 else H
    def at(ph):                                          # phase in [0,1) of the FULL period, h modulo constants
        ph=np.atleast_1d(ph)%1.; u=ph*(2 if sg<0 else 1); g=np.where(u>=1,sg,1.)
        v=s.at(h,u%1.)*g[:,None]; return (v-v[:,:1])@Ev.T
    ph=np.arange(400)/400; v=at(ph); B=o.fields(v)[2][:,0]; return at,P,ph[np.argmin(B)]                         # reference phase: smallest central B
class Prob:
    def __init__(p,kind,M): p.kind,p.M=kind,M
    def split(p,u): M=p.M; X=np.zeros((M,K,nx)); n=M*K*(nx-1); X[:,:,1:]=u[:n].reshape(M,K,nx-1); return X,u[n:]
    def join(p,X,q): X=X-X[:,:,:1]; return np.r_[X[:,:,1:].ravel(),q]
    def F(p,u,ref,jac=True):
        X,q=p.split(u); M=p.M; m1=nx-1; n=M*K*m1; T=np.full(M,q[0]) if p.kind=='torus' else q; tt=np.repeat(T,K)/K
        E,S,dT=flow(X.reshape(M*K,nx),tt,NT//K,jac); E=E-E[:,:1]; E=E.reshape(M,K,nx)
        if p.kind=='torus': R,dR=rot(M,q[1]); W=R@X[:,0]
        else: W=np.roll(X[:,0],-1,0)
        r=np.empty((M,K,nx)); r[:,:-1]=E[:,:-1]-X[:,1:]; r[:,-1]=E[:,-1]-W; Xr,dt,dth=ref
        ph=[((X-Xr)*dt).sum()] if p.kind=='torus' else [((X-Xr)[j]*dt[j]).sum() for j in range(1)]
        if p.kind=='torus': ph.append(((X-Xr)*dth).sum())
        else: ph+= [((X-Xr)[j]*dt[j]).sum() for j in range(1,M)]                                                  # laps: section condition at each lap
        r=np.r_[r[:,:,1:].ravel(),ph]
        if not jac: return r
        S=(R0@S)[:,1:,1:]; dT=(dT@R0.T)[:,1:]/K; J=np.zeros((len(r),len(u))); ix=lambda j,s:slice((j*K+s)*m1,(j*K+s+1)*m1)
        for j in range(M):
            for s in range(K):
                i=j*K+s; J[ix(j,s),ix(j,s)]+=S[i]; J[ix(j,s),n+(0 if p.kind=='torus' else j)]=dT[i]
                if s<K-1: J[ix(j,s),ix(j,s+1)]-=np.eye(m1)
            if p.kind=='torus':
                for l in range(M): J[ix(j,K-1),ix(l,0)]-=R[j,l]*np.eye(m1)
                J[ix(j,K-1),n+1]=-(dR[j]@X[:,0])[1:]
            else: J[ix(j,K-1),ix((j+1)%M,0)]-=np.eye(m1)
        if p.kind=='torus': J[n,:n]=dt[:,:,1:].ravel(); J[n+1,:n]=dth[:,:,1:].ravel()
        else:
            for j in range(M): a=j*K*m1; J[n+j,a:a+K*m1]=dt[j,:,1:].ravel()
        return r,J
    def ref(p,X):
        f=o.rhs(X.reshape(-1,nx)).reshape(X.shape); f=f-f[:,:,:1]; dt=f/np.linalg.norm(f)
        if p.kind=='laps': dt=f/np.linalg.norm(f.reshape(p.M,-1),axis=1)[:,None,None]
        k=np.arange(-(p.M//2),p.M//2+1); th=np.arange(p.M)/p.M; E=np.exp(2j*np.pi*np.outer(th,k)); d=(E*(2j*np.pi*k)@E.conj().T/p.M).real; g=np.einsum('ij,jsk->isk',d,X); ng=np.linalg.norm(g); return X.copy(),dt,g/max(ng,1e-12)
def diag(p,X,q):
    """how far the object is from a periodic orbit: size of the theta dependence, and its part that is not a time shift"""
    f=o.rhs(X.reshape(-1,nx)).reshape(X.shape); f-=f[:,:,:1]; _,_,g=p.ref(X); m=X-X.mean(0); amp=np.sqrt((m**2).sum(2).mean()); sc=np.sqrt(((X-X.mean((0,1)))**2).sum(2).mean()); g2=g-f*((g*f).sum(2)/(f*f).sum(2))[:,:,None]; return amp/sc,np.linalg.norm(g2)
def newton(p,X,q,tag,it=int(os.environ.get("IT",40)),tol=1e-8):
    f=D+'/data/%s.npz'%tag; hist=[]; i0=0
    if os.path.exists(f):
        z=np.load(f); X,q=z['X'],z['q']; hist=z['hist'].tolist(); i0=len(hist)
        if bool(z['done']): return X,q,hist,str(z['why'])
    u=p.join(X,q); why='iterations'; t0=time.time()
    for i in range(i0,it):
        X,q=p.split(u); ref=p.ref(X)
        try: r,J=p.F(u,ref)
        except FloatingPointError: why='flow failed'; break
        d=np.linalg.solve(J,-r); del J; nr=np.sqrt((r**2).mean()); nd=abs(d).max(); a=min(1.,.25/nd); lam=1.
        while True:                                                                                                    # residual must fall
            try: r2=p.F(u+a*d,ref,False); ok=np.sqrt((r2**2).mean())<(1-.1*a)*nr or nr<1e-9
            except FloatingPointError: ok=False
            if ok or a*nd<1e-4: break
            a*=.4
        amp=diag(p,X,q); hist.append([nr,nd,a,*amp,*np.r_[q,0][:2]]); print('  %s it %d res %.2e step %.2e a %.1e | theta-size %.3e non-shift part %.3f | q %s %.0fs'%(tag,i,nr,nd,a,*amp,np.round(q,5),time.time()-t0),flush=True)
        if a*nd<1e-4: why='no descent'; break
        u=u+a*d; X,q=p.split(u); X,q=X.copy(),q.copy(); np.savez(f,X=X,q=q,hist=np.array(hist),done=False,why='')
        if nd<tol: why='converged'; break
        if p.kind=='torus' and not 1<q[0]<40 or p.kind=='laps' and (q.min()<.5): why='period out of range'; break
    X,q=p.split(u); np.savez(f,X=X,q=q,hist=np.array(hist),done=True,why=why); return X,q,hist,why
if __name__=='__main__':
    kind,names=sys.argv[1],sys.argv[2].split(':'); L=[load(n) for n in names ]; sec=np.arange(K)/K
    if kind=='laps':
        X=np.array([at(p0+.0+sec) for at,P,p0 in L]); q=np.array([P for _,P,_ in L]); tag='laps_'+'_'.join(names)
    else:
        M=9; th=np.arange(M)/M; amp=float(sys.argv[4]); w=1-amp*(1-np.cos(2*np.pi*th))/2; rho=float(sys.argv[3]); lead=0.      # weight of A runs from 1 to 1-amp: amp=1 joins A and B
        (a1,P1,s1),(a2,P2,s2)=L; X=np.array([w[j]*a1(s1+lead*np.sin(2*np.pi*th[j])+sec)+(1-w[j])*a2(s2+lead*np.sin(2*np.pi*th[j])+sec) for j in range(M)]); q=np.array([w.mean()*P1+(1-w.mean())*P2,rho]); tag='torus_%s_%s_%g_%g'%(*names,rho,amp)
    if os.environ.get('GRID'): tag+='_'+os.environ['GRID'].replace(',','_')
    p=Prob(kind,len(X)); X,q,h,why=newton(p,X,q,tag); print('RESULT',tag,why,'res %.1e'%h[-1][0] if h else '','q',np.round(q,5),'theta-size %.3e non-shift %.3f'%diag(p,X,q),flush=True)
