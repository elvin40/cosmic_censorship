"""Newton with the natural (step-size) test: the damping uses |J^-1 F|, which does not depend on the conditioning of the equations at the cone. args nt nx fieldfile"""
from newt3 import *
import scipy.linalg as sl
def nat(p,u,it=25,tol=1e-9,verb=False,lam0=1.):
    lam=lam0; sc=np.r_[np.full(p.n,1/np.sqrt(p.n)),10.]; tr=[]
    with np.errstate(all='ignore'):
        for i in range(it):
            R,J=p.F(u,True)
            if not np.isfinite(R).all(): return u,tr,False
            lu=sl.lu_factor(J); d=-sl.lu_solve(lu,np.r_[R,np.zeros(len(u)-p.n)]); nd=np.linalg.norm(d*sc); tr.append(nd)
            if verb: print('   ',i,'step %.2e'%nd,'res %.2e'%np.abs(R).max(),'P %.5f'%(1/u[p.n]),'lam %.3f'%lam)
            if nd<tol: return u+d,tr,True
            lam=min(1.,2*lam)
            for _ in range(12):
                v=u+lam*d; Rv=p.F(v)
                if np.isfinite(Rv).all() and np.linalg.norm(sl.lu_solve(lu,np.r_[Rv,np.zeros(len(u)-p.n)])*sc)<(1-lam/4)*nd: break
                lam/=2
            else: return u,tr,False
            u=v
    return u,tr,False
def Jn(a):
    t0,hp,nt,nx=a; p=Prob(nt,nx,alt=True); s=np.arange(nt)/nt; Y=S(t0+s*hp)-(S(t0)+S(t0+hp))/2; w=p.pack(CubicSpline(z['x'],Y.T)(p.o.x).T,.5/hp); v,tr,ok=nat(p,w); return a,ok,tr,info(p,v),v
if __name__=='__main__':
    nt,nx=int(sys.argv[1]),int(sys.argv[2])
    if len(sys.argv)>3: z=dict(np.load(sys.argv[3])); S=CubicSpline(z['t'],z['Y'])
    L=[(t0,hp,nt,nx) for t0 in np.arange(z['t'][0]+.1,z['t'][-1]-3.8,.4) for hp in (3.7,3.8)]; B=[]
    with get_context('fork').Pool(6) as P:
        for a,ok,tr,i,v in P.imap(Jn,L): print('t0 %.1f H %.2f'%a[:2],ok,'steps',['%.1e'%x for x in tr[:2]+tr[-2:]],{k:round(float(x),5) for k,x in i.items()},flush=True); B.append((ok,v))
    np.savez('newt4_%d_%d.npz'%(nt,nx),nt=nt,nx=nx,u=np.array([b[1] for b in B]),ok=[b[0] for b in B])
