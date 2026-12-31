"""Backgrounds on [0,1] in x=r/r_C, Fourier in tau (h(t+P/2)=-h(t)); polished by the collocation Newton of ../third/dss.py. Caches sol_*.npz here."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','4'); sys.dont_write_bytecode=True
import numpy as np, resource
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../third',D+'/../ladder']
import dss
def load(nm,nt,nx,verb=False):
    f=f'{D}/sol_{nm}_{nt}_{nx}.npz'
    if not os.path.exists(f):
        p=dss.Prob(nt,nx)
        if nm=='s1':
            os.environ.setdefault('NUMBA_CACHE_DIR',D+'/cache'); os.chdir(D+'/../third'); from flo import sampled; h,H,_=sampled('thr',nt,nx); os.chdir(D)
        else:
            import full; from scipy.interpolate import make_interp_spline
            s,h0,H=full.load(D+'/../ladder/'+{'s2':'s2r','s3':'s3a'}[nm]+'.npz'); t0=s.t(H)/H; q=np.r_[t0-1,t0,t0+1]; h=make_interp_spline(q,np.vstack([-h0,h0,-h0]),k=9,axis=0)(np.arange(nt)/nt)@s.ev(p.o.x).T
        u,r,ok=p.newton(np.r_[h.ravel(),.5/H],it=12,tol=1e-11,verb=verb)
        print(nm,nt,nx,'residual %.1e'%r,ok,{k:float('%.7g'%v) for k,v in dss.info(p,u).items()},'rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20,flush=True); np.savez(f,u=u)
    p=dss.Prob(nt,nx); return p,np.load(f)['u']
if __name__=='__main__': load(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),True)
