"""Newton for the alternating interior with the (t,x) field of the tuned evolution as the guess. args nt nx"""
import sys,os; E=os.path.abspath('../examples'); sys.path.insert(0,E); sys.dont_write_bytecode=True
import warnings; warnings.filterwarnings('ignore')
from dss import *; from scipy.interpolate import CubicSpline; from multiprocessing import get_context
z=dict(np.load('field.npz')); S=CubicSpline(z['t'],z['Y'])
def J(a):
    t0,hp,nt,nx=a; p=Prob(nt,nx,alt=True); s=np.arange(nt)/nt; Y=S(t0+s*hp)-(S(t0)+S(t0+hp))/2; h=CubicSpline(z['x'],Y.T)(p.o.x).T; w=p.pack(h,.5/hp); r0=np.sqrt(np.mean(p.F(w)**2)); v,r,ok=p.newton(w,tol=1e-10,it=80); return a,ok,r0,r,info(p,v),v
if __name__=='__main__':
    nt,nx=int(sys.argv[1]),int(sys.argv[2]); L=[(t0,hp,nt,nx) for t0 in (.3,.8,1.3,1.8,2.3,2.8) for hp in (3.65,3.75,3.85)]; B=[]
    with get_context('fork').Pool(8) as P:
        for a,ok,r0,r,i,v in P.imap(J,L): print('t0 %.1f H %.2f'%a[:2],ok,'res0 %.2e res %.2e'%(r0,r),{k:round(float(x),5) for k,x in i.items()},flush=True); B.append((r,v))
    np.savez('newt3_%d_%d.npz'%(nt,nx),nt=nt,nx=nx,u=np.array([b[1] for b in B]),r=[b[0] for b in B])
