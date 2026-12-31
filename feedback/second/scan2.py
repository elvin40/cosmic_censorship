import os; os.environ['OMP_NUM_THREADS']='1'; os.environ['VECLIB_MAXIMUM_THREADS']='1'
from modes import *; from multiprocessing import get_context
s,u=mk_('sol/thr_two.npz',8); u,_,_=Two(8,ln=s.ln,xm=s.xm).newton(u,verb=False); H=u[-1]
def g(z): M=mat(s,u,z); p,l=np.linalg.slogdet(square(s,M)); return z,p,l,smin(s,M)
if __name__=='__main__':
    O=np.linspace(0,1,9); L=np.arange(.08,.5,.06)
    with get_context('fork').Pool(8) as P:
        for z,p,l,m in P.imap(g,[a+1j*o*np.pi/H for o in (0,1) for a in np.arange(.06,.5,.03)]): print('%.3f %.2f phase %.3f log %.3f smin full %.1e'%(z.real,z.imag*H/np.pi,np.angle(p),l,m),flush=True)
    with get_context('fork').Pool(8) as P: r=P.map(g,[a+1j*o*np.pi/H for a in L for o in O],chunksize=1)
    np.set_printoptions(precision=4,linewidth=160,suppress=True); print('rows rate',L,'columns frequency/(pi/H)',O); print(np.array([q[3] for q in r]).reshape(len(L),-1))
