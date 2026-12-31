"""Least-squares iteration for the central field alone: unknown = Fourier coefficients of h(t,0) and log H; residual = field on the line w1 (1-x<=0.15) minus the analytic series at C (third/dn.py, 'res', with the FFT march of seed.py).
Levenberg damping; columns of the Jacobian in parallel processes; the state is saved after every step (st/red_<out>.npy) and resumed.  usage: HX=.. reduced.py out K ndn iterations states..."""
import os; os.environ['OMP_NUM_THREADS']='1'; os.environ['VECLIB_MAXIMUM_THREADS']='1'
from seed import *; from multiprocessing import Pool
def work(a): K,ndn,U,w1,w2=a; d=FDN(K,ndn,ymatch=.15,oC=20,w0=.002,cfl=.4); np.seterr(all='ignore'); return d.res(U,w1,w2)[0]
if __name__=='__main__':
    a=sys.argv; out,K,ndn,mx=a[1],int(a[2]),int(a[3]),int(a[4]); f=D0+'/st/red_%s.npy'%out; H=float(os.environ['HX']); np.seterr(all='ignore')
    if os.path.exists(f): u=np.load(f)
    else:
        C=[];HH=[]
        for g in a[5:]: c,h_=cen(D0+'/st/'+g); c=align(c)[:K]; C.append(np.r_[np.log(abs(c)/h_),np.unwrap(np.angle(c))]); HH.append(h_)
        w=lag(1/np.array(HH),np.array([1/H]))[0] if len(HH)>1 else [1.]; q=sum(x*v for x,v in zip(w,C)); c=H*np.exp(q[:K]+1j*q[K:]); u=np.r_[c.real,-c.imag,np.log(H)]
    d=FDN(K,ndn,ymatch=.15,oC=20,w0=.002,cfl=.4); n=len(u); NP=int(os.environ.get('NP','12')); t0=time.time(); sc=np.r_[1/(1+np.arange(K)),1/(1+np.arange(K)),1.]      # scale of the unknowns
    with Pool(NP) as p:
        par=lambda U,w1,w2:np.concatenate(p.map(work,[(K,ndn,q,w1,w2) for q in np.array_split(U,min(NP,U.shape[1]),axis=1)]),1)
        for it in range(mx):
            w1,w2=d.lines(u[:-1],np.exp(u[-1])); ep=1e-7; R=par(u[:,None]+np.c_[np.zeros(n),ep*np.diag(sc)],w1,w2); r=R[:,0]; J=(R[:,1:]-r[:,None])/ep; T=np.r_[d.tangent(u[:-1]),0]*sc; A=np.vstack([J,T]); U_,S,V=np.linalg.svd(A,full_matrices=False); g=U_.T@np.r_[r,0]; nr=np.linalg.norm(r)
            mus=S[0]*10.**np.arange(-13,-1); D=np.array([-(V.T@(g*S/(S*S+m*m)))*sc for m in mus]).T; Q=par(u[:,None]+np.c_[D,.3*D],w1,w2); q=np.linalg.norm(Q,axis=0); q[~np.isfinite(q)]=np.inf; j=q.argmin()
            print('it %d residual %.3e P %.7f sv %.1e..%.1e w1 %.1f w2 %.1f | best trial %.3e (mu index %d, factor %s) |du| %.1e  %.0fs'%(it,nr,2*np.exp(u[-1]),S[0],S[-1],w1,w2,q[j],j%12,'1' if j<12 else '.3',np.linalg.norm(np.c_[D,.3*D][:,j]),time.time()-t0),flush=True)
            if not q[j]<nr*(1-1e-3): break
            u=u+np.c_[D,.3*D][:,j]; np.save(f,u)
