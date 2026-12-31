"""Newton for zeros of the determinant. args: file out z1 z2 ... (K of the file, saved per root)"""
import os
for k in ('OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS'): os.environ[k]='1'
from modesm import *; from multiprocessing import get_context
f=sys.argv[1]; z_=np.load(f); K=int(z_['K']); s,u,t=mk_(f,K,rtol=1e-9); s.ptol=1e-6
def go(z):
    for i in range(9):
        d=1e-3; M=square(s,mat(s,u,z)); D=(square(s,mat(s,u,z+d))-square(s,mat(s,u,z-d)))/2/d; st=1/np.trace(np.linalg.solve(M,D)); z=z-st
        if abs(st)<1e-6: break
    return z,abs(st),smin(s,mat(s,u,z))
if __name__=='__main__':
    a=t.info(u)['a']
    with get_context('fork').Pool(6) as P,open(sys.argv[2],'a') as o:
        for z0,r in zip(sys.argv[3:],P.imap(go,[complex(q) for q in sys.argv[3:]],chunksize=1)): print(f,'K',K,'P %.6f 1-<a> %.6f'%(2*u[-1],1-a),'start',z0,'root',np.round(r[0],6),'step %.0e smin %.1e'%r[1:],'multiplier',np.round(np.exp(r[0]*u[-1]),3),file=o,flush=True)
